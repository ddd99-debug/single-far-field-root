# Whole proof: initial source, physical first return, and optical qualification

Status: AUTHOR_RESEARCH_UNVERIFIED. All new steps below belong to this
single proposition. No helper report or earlier author packet is a
mathematical premise. Native fact identifiers are cited at their scopes.

## 1. The positive optical scale precedes the approximation

Use fact_id 34fbf721b9d4334b with the fixed B0,p and its prospective
θ*. Its statement (1)–(5) is exactly S1–S2: the full passive coefficient,
original load, all three Gram columns, and the even term in Z remain.
In particular Z is the observation of an outgoing Helmholtz field on
the connected own exterior G_B0, and its half-turn-odd part is nonzero.
It follows that x=||Z||X>0.

The point Poisson source is singular only at its boundary point. If its
full FF4 combination F_Z vanished, take a sphere strictly enclosing B0.
The outgoing representation outside this sphere has the convergent
expansion exp(ikr)Σ_(j≥0)r^(-j-1)a_j(ω). Its first coefficient is
F_Z/(4π), and substitution in Helmholtz gives
2ik(j+1)a_(j+1)=[Δ_S²+j(j+1)]a_j. Thus every coefficient vanishes.
Interior analytic continuation gives zero on connected G_B0, contradicting
the nonzero observation. This is precisely the zero-far-field argument
in fact_id edce6d1507222d53, proof §0, applied away from the boundary
source. It requires no regularity at that point. Consequently
0<pF=||F_Z||L²≤x. All of x,pF,ξ=pF/128 and ε=pF/(384x) are fixed
before any profile, gap, grid or physical scale. In particular ε≤1/384.

The native full-source estimate uses ONE fε for every sufficiently small
δ. Passing δ→0 in its inequality, with fε fixed, gives
||Obs E0(q0 fε)-Z||Yplus≤εx=ξ/3. The explicit fε is
-J b_(σ,heat)-r*, where b is the physical-mass-one bump followed by
angular heat convolution. Its native derivative bound is

 F_j^34(ε)=|r*|+J A_j B_j Jmin^-1 σ^(-j-2),
 σ=min(σ0,ε||Z^-||X/[12(1+C_loc)]).                    (P1)

The positive heat time and constants C_loc,B_j,Jmin,A_j are the ones
defined in fact_id 34fbf721b9d4334b, proof §5. The constant term -r*
produces exactly the passive even contribution -r*E0 q0. There is no
division by q0, complex ordinary velocity, or new physical incident.

## 2. A single finite polynomial, including its nonaffinity debit

On each angular circle use K_N(v)=|Σ_(j=0)^N exp(ijv)|²/(N+1)
with measure dv/(2π). Its integral is one and it is nonnegative. Form
fN by product convolution with the angular pullback of fε. It is real
and has degrees ≤N in each variable. Derivatives commute with convolution;
their supremum bounds do not increase. Applying the same physical-chart
conversion as in (P1) gives ||fN||Cj≤F_j^34(ε), for the SAME fN and
every fixed j. No mean preservation in physical area is assumed.

Let D1 be a bound on the two angular first derivatives of fε. For
0<|v|≤π, the elementary bound
K_N(v)≤min(N+1,C/[(N+1)v²]) gives
∫dist(v,0)K_N(v)dv/(2π)≤C_Fejer log(N+2)/(N+1): split the integral
at (N+1)^-1 and integrate v and 1/v on the two pieces. In two variables
the two distances add. Hence

 ||Obs E0(q0(fN-fε))||Yplus
 ≤2C_Fejer K_A D1 log(N+2)/(N+1).                      (P2)

Choose one finite N so (P2) is ≤ξ/3. Then select an odd m>max(N,2) and
κ=min(1,ξ/[3(1+K_A)])>0. Define f=fN+κ cos(mφ). Since the extra
response is bounded by κ K_A≤ξ/3, (S3) follows without changing Z.
For every fixed j its added cost is at most κ A_j(1+m)^j, giving (S4).
The native heat/bump price, Fejer degree, and added mode are all now fixed.
In particular p0:=||F_V0||L²≥pF-ξ=127pF/128 and v0≥x-ξ.

The nonzero response proves f is nonzero. Its finite Fourier series is
real analytic on the connected torus, so it cannot vanish on an open
patch: propagate its zero analytic germ through overlapping charts.

Here is a separate paid NONAFFINITY argument, stronger than simply
breaking the original axial symmetry. Use the ambient normal extension
H_f in §3 and set B(u)=(I+uH_f)B0 for |u|≤a_pre, where a_pre>0
is a fixed small geometric interval with volume ≥|B0|/2. Let
c(u)=|B(u)|^-1∫_(B(u))z dz be its centroid and define the real odd
central moment

 M_m(u)=Re ∫_(B(u))[(z1-c1(u))+i(z2-c2(u))]^m dz.       (P3)

At u=0 the centroid and this moment are zero by rotation symmetry.
Differentiating the change of variables z=w+uH_f(w), followed by
the divergence theorem, gives

 M_m'(0)=∫Σ0 Re[(y1+iy2)^m] f(y)dS_y
          -m Re[(c1'(0)+ic2'(0))∫B0(w1+iw2)^(m-1)dw].

The second term is zero by rotation symmetry, since m-1≥2. In the
first term, write ρ(θ)=R+r cosθ>0. The φ-degree of fN is <m, so its
integral against cos(mφ) is zero for each θ. The added term gives

 d_m:=M_m'(0)=κπ∫_0^(2π)ρ(θ)^m J0(θ)dθ>0.            (P4)

There is a fully finite pre-source bound Q_m≥max(1,sup_|u|≤a_pre
|M_m''(u)|). To obtain it, use the exact change of variables above:
volume and raw moments are integrals of polynomials in u, H_f and
DH_f; c(u) is their quotient with denominator ≥|B0|/2. Differentiate
twice, use |w|≤40/k, ||H_f||C1, the finite integer m and this positive
denominator. This is a recipe from known profile/geometry data, not a
supremum of successful residuals. Put

 a_nc=min(a_pre,d_m/Q_m)>0.                             (P5)

Taylor's integral remainder gives M_m(u)≥u d_m-Q_m u²/2≥u d_m/2
for 0<u≤a_nc. Every centrally symmetric bounded body is symmetric
about its centroid and has all odd central moments zero. Every
invertible affine image of B0 is centrally symmetric. Thus B(u) is
not any such image on this entire positive interval. The cost of κ
and m already occurs in (S3)–(S4), all forward constants below, and
the later inequality t≤a_nc. No auxiliary zero-cost perturbation is used.

## 3. Complete outer geometry and fixed-domain inverse

Choose ρ0<min(reach(Σ0)/8,1/(4k)), a fixed complete Fermi atlas and
χ=1 on |z|≤ρ0/3, supported in |z|<ρ0. The extension H_b=χ(z)b(y)ν0(y)
obeys ||H_b||Cj≤E_j||b||Cj, where E_j is the finite product/chain-rule
sum of the fixed Fermi-coordinate derivatives, ν0 derivatives and
ρ0^-i||χ_fixed^(i)||∞, i≤j. Support lies inside41/k and is not
shrunk to avoid the inner material. The map is applied only to B0.

On a preliminary C6 ball impose E_1 rpre<1/4 and
E_0 rpre<min(ρ0/4,1/(2k)). The equation w=z-H_b(w) is a global
contraction, so Ψ_b=I+H_b has a global smooth inverse. Its determinant
is positive. Put F_b=DΨ_b, j_b=det F_b and α_b=|F_b^-Tν0| on Σ0.
The actual formulas are

 ν_b∘Ψ_b=F_b^-Tν0/α_b,
 dS_b∘Ψ_b=j_b α_b dS0.                                (P6)

Shrink the preliminary radius so j_b α_b≤4 and the dot ν0·ν_b is
positive. Reach is controlled directly: on finitely many smaller
normal-coordinate disks the reference differential has singular value
≥σgeo>0 and variation ≤σgeo/4; outside these diagonal neighborhoods
the reference normal tube has separation ≥dgeo>0. A C¹ perturbation
<σgeo/8 on disks and C0 perturbation <dgeo/4 off them preserves
injectivity by the mean-value estimate and the separated-pair estimate.
Thus one fixed rout>0 is a lower reach bound throughout the ball.
All material, boundary and own-exterior connectedness properties are
preserved by the ambient diffeomorphism.

On Ω0=B_(45/k)\closure B0 and V0w={u∈H¹(Ω0):TrΣ0 u=0}, retain the
ENTIRE outgoing sphere operator Λ45. On a spherical harmonic of degree
l its multiplier is k h_l^(1)'(45)/h_l^(1)(45); every l and every
azimuthal index is retained. The sphere is fixed by all maps. With
ℓp=〈∂r p-Λ45 p,Tr(·)〉, set

 A_b(u,v)=∫Ω0[(j_b F_b^-1F_b^-T)∇u·∇bar v-k²j_bu bar v]
                  -〈Λ45Tr u,Tr v〉.                    (P7)

At b=0 its full inverse norm κ0 is finite by the complete outgoing
inverse construction of fact_id 9c6765dbbdd8695f, proof I§0/II.1.
The original coefficient-one load ℓp never changes. No interior
eigenfrequency or hidden fluid mode is removed.

Take the maxima of first and second matrix derivatives of det F and
(det F)F^-1F^-T on ||F-I||≤1/4. Multiply by the fixed form/extension
norm factors. This gives finite c_A,c_1,c_2 with

 ||A_b-A_c||≤c_A||b-c||C1,
 ||DA_b[h]||≤c_1||h||C1,
 ||D²A_b[h,g]||≤c_2||h||C1||g||C1.                    (P8)

Their spatial W³,∞ analogues are finite product sums using C6 norms.
Choose κ0 c_A rpre≤1/4. Then ||A_b^-1||≤(4/3)κ0<K_B:=2κ0.
The solution u_b=A_b^-1ℓp is the pulled COMPLETE total field U_Bb∘Ψ_b.
The inverse series and the finite coefficient Taylor formula justify
operator-norm differentiation. Along the fixed direction f,

 u'_b=-A_b^-1 A'_b[f]u_b,
 u''_b=2A_b^-1 A'_b[f]A_b^-1 A'_b[f]u_b
                         -A_b^-1 A''_b[f,f]u_b,
 ||u''_b||H¹≤(2K_B³(c_1F_1)²+K_B² c_2F_1²)||ℓp||=:H*. (P9)

The mixed derivative has the two ordered first-derivative products
and the mixed second coefficient derivative. It therefore has a
bound C||h||C1||g||C1 on this entire open height ball.

## 4. Strong observations, actual transport, and all finite costs

For outgoing differences, trace on S45 followed by full sphere
extension is a bounded map H¹(Ω0)→Yplus, of norm Cobs. The sphere
Green representation gives a direct bound: volume kernels and their
x derivatives through order two are separated by at least1/k on Aplus;
the complete FF4 kernels exp(-ikω·z) and their normal derivatives have
bounded first two covariant ω derivatives. Bound their dual trace norms
and integrate on the compact sphere. This retains full complex FF4 and
the fixed annulus; it requires no inward domain of a changed outer field.

The Eulerian velocity for b→b+u f is H_f∘Ψ_b^-1, whose actual normal
component is f_b. Differentiating the zero complete Dirichlet trace
gives the outgoing Eulerian derivative -E_Bb(q_b f_b), by uniqueness
on the COMPLETE own exterior. Therefore

 D[Obs s_Bb][f]=-V_b.                                  (P10)

Because χ'=0 at Σ0, F_bν0=ν0, α_b(ν0·ν_b)=1 and

 q_b∘Ψ_b=α_b ∂ν0u_b,
 (q_b f_b)∘Ψ_b=f ∂ν0u_b.                              (P11)

This scalar identity does not remove the area factor in (P6). In
particular all boundary integrals still have j_b α_b dS0.
Integrating (P9) after the fixed observer gives S5 with
M=max(1,Cobs H*/2), Lresp=max(1,Cobs H*).
The mixed derivative gives ||V_b-V_c||Yplus≤Cmix||b-c||C6. Shrink
rB≤rpre so Cmix rB≤v0/4. This proves the norm reserve in S5 using
the new f, not ac6's old special profile.

For completeness, fixed nested COMPLETE fluid collars admit the local
estimate
||u||H⁴(Wi)≤C_i(||L_bu||H²(W_(i+1))+||u||H¹(Ω0)),
L_b=div(j_bF_b^-1F_b^-T∇·)+k²j_b.
This is the actual coefficient-controlled estimate proved in fact_id
9c6765dbbdd8695f, proof II.2. Uniform ellipticity, fixed chart separations
and W³,∞ coefficient bounds are exactly those already paid. For a
difference, L_b(u_b-u_c)=-(L_b-L_c)u_c with zero complete wall trace.
Its finite Leibniz sum is bounded in H² by the W³,∞ coefficient
difference times ||u_c||H⁴. The full inverse handles the H¹ term.
Thus the field has uniform H⁴ bounds and Lipschitz H⁴ differences.
Trace for the normal derivative gives H^(5/2)(Σ0), embedded in C¹,α
for α<1/2, and (P11) gives actual C¹ conormal control. Let H_B,Q_B
be twice these bounds; the states in the construction have strict slack.

For each higher fixed j, differentiate coefficients through j+6 orders.
Tangential difference quotients give derivatives with a tangential index;
the positive normal coefficient solves for the highest remaining normal
derivative. Induction gives H^(j+4) estimates. The difference forcing
is the full Leibniz sum
Σ_(β≤α) binom(α,β)∂^β(coefficient difference)
                              ∂^(α-β)(field derivative).
Along b=u f, every coefficient difference has a factor |u-v| and
finite constants from E_i,F_i, i≤j+6. Combining the complete inverse,
this induction, trace, and (P11) gives pulled field and conormal
costs ≤C_field,j|u-v|. The constants are determined on a fixed
|u|≤rB/(2F_6^+) interval before n,h. This argument does not
differentiate a small-h source-convergence estimate.

Here are explicit all-order geometry recurrences. Write Ξ_b=Ψ_b^-1.
For order zero, Ξ_b-I=-H_b∘Ξ_b; for order one,
DΞ_b-I=-(F_b∘Ξ_b)^-1(DH_b∘Ξ_b). For j≥2,

 D^jΞ_b=-(F_b∘Ξ_b)^-1
   Σ_(π partition of {1,…,j}, |π|≥2)
   (D^|π|Ψ_b∘Ξ_b)[D^|Q1|Ξ_b,…,D^|Q_|π||Ξ_b].          (P12)

All derivatives of Ξ on the right have smaller order. Starting with
||F_b^-1||≤4/3, (P12) supplies finite numerical polynomials in
E_i,F_i and fixed chart factors. Differentiating these identities
in u bounds inverse path length with the same |a| factor. Product
and reciprocal differentiation of (P6) gives actual normals, physical
areas and reciprocal areas. Regraph over any intermediate wall by
its nearest-normal projection; the fixed reach and differential
singular-value margin bound the first inverse derivative and (P12)
bounds the rest. Thus all ambient/inverse displacement, path length,
normal/area and regraph costs are ≤C_geom,j|a|. There is no infinite
list of new smallness constraints: one fixed f and a finite C6
radius give the controller; each requested higher j has its own
finite price, with its necessary higher profile derivatives.

Finally P6 and |ν0·ν_b|≤1 give
||f_b||L²(∂B_b)≤2||f||L²(Σ0)=C_f.                     (P13)
This physical-area bound will enter the divisor, not a coordinate norm.

## 5. One noncircular δ, finite n, and positive h at the same roots

All constants in §§1–4 and a_nc are fixed. Choose one δ>0 below
the native34 profile interval, its source interval, 1/(2k), and
one quarter of the available continuation width, also requiring
C_Lδ≤ξ. Native34 supplies the two phase-point conditions for this
same θ*. Shrinking the named available width to4δ puts the literal
affc housing convention δ=min(width/4,1/(2k)) at this chosen value;
the original actual W0 is merely restricted, not redefined.

Since ||Wδ-V0||X≤2ξ and v0≥127x/128, their real pairing is positive.
Thus ell=δ||Wδ||X, η,μ,e* in S6 are all strictly positive and fixed.
The full continuum Gram lower bound is of order δ² in the first
two columns and order one in the third, as native34 states. We now
freeze δ; no uniformity of source constants as δ→0 is used.

Apply fact_id affc6ad13adab66d at its initial source parameter τsrc=0.
Its shifted n×n grid, total real-row perturbation ≤s^8, removed p0 row,
nonzero fixed horizontal feedback row, positive-strength box, full
passive feedback and all three source columns give, for sufficiently
large even n,

 Rsrc=Obs[U_B0-(U_Cδ+H_n c_n)]=s²L+εsrc,
 ||εsrc||Yplus≤Csrc(δ)s³,
 c_n=ρ_n c0, G_n=(H_n^∞)*H_n^∞,
 b_n=4πH_n^∞(-d), (A_n-ikG_n)c_n=b_n.                 (P14)

A_n is the real symmetric six-entry interpolation target from that
fact. Its third equation is retained even though c_n,3=0. Its proof
§§1–5 supplies an eventual threshold Nsrc with positive full Gram,
3/4<ρ_n<5/4, feedback and two-row balancing contraction margins,
nonzero distinct row directions, and exposed source-zero chart margins.
The outer f is not a source row: it has no effect on these native
source assertions. Its effect on all required accuracy thresholds is
included through the now frozen ξ,η,e*,M,Lresp,a_nc.

Choose ONE finite even n≥max(8,Nsrc), s=2π/n, meeting all those
source predicates and the finite intersection

 s≤1,
 max(1,Csrc)s≤min(ellη/32,ell/64,δξ/2),
 s²ell≤e*/8,
 t C*≤ξ,     t=s²δ≤a_nc.                              (P15)

Every right side is already positive and independent of n,h; these
conditions hold for every sufficiently large even n. The Fourier
degrees N,m are independent of n. Nothing sets N=n or m=n.

Fix the complete n² real rows, endpoints, directions, route lengths,
disjoint routes, protected six-control patch, smooth defining functions,
positive route clearances, strength box Kβ and symmetric target box KA.
Let gK>0 be the minimum full finite Gram eigenvalue on that compact box
and d_n>0 the original affc finite-box separation reserve. d_n is used
only in initial qualification, never as a floor for the moved outer body.

The physical channels have the literal dimensionless radii
r_p(h)=ell_p h(1+hβ_p), divided by k physically, and rounding width
h²/(100k). Let t_h=h³exp(-μch/h), where μch>0 is the native disk
attenuation constant. At the UNIQUE small real six-root solution

 Re Z_h=t_h² A_n,      |u_h|≤C_A h³,                    (P16)

retain all three complete moment-normalized lifts w_h,j, their
complementary field v_h, the complete Gram and the original-plane load.
Define Hhat_h=w_h/t_h, Ghat_h=(Hhat_h^∞)*Hhat_h^∞ and
bhat_h=4πHhat_h^∞(-d). In these formulas the hats use the actual
physical lifts pulled to their own physical domain. The exact source is

 U_Dh=v_h+Hhat_h c_h,
 c_h=(A_n-ikGhat_h)^-1 bhat_h,
 c_h-c_n=(A_n-ikGhat_h)^-1
              [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].         (P17)

The last identity retains all off-diagonal Gram terms and the actual
third coefficient. The six roots, background, lifts and load in it
are evaluated at the SAME h, rows, routes and u_h.

Here is the complete physical error modulus used, from the actual
aperture measures of all three lifts. Let their TV bound be M_TV,
mass error e_mass(h)→0 and aperture diameter d_ap(h)→0. Let K0plus,
K1plus bound the full Yplus Poisson kernel and its first source
derivative on Γδ. On the frozen source boxes write
c(β,A)=(A-ikG(β))^-1b(β), Cc=sup|c(β,A)| and
HK=sup||H(β)||Yplus. This box coefficient can have a nonzero third
entry; c_n is its particular initial-path value. Let Δb and ΔG be
the uniform box bounds on ||bhat_h-b(β)|| and ||Ghat_h-G(β)||, and set

 ec=2(Δb+kΔG Cc)/(k gK),
 eH=sqrt(3)(K0plus e_mass+K1plus d_ap M_TV),
 Eplus(h)=Cbg K0plus h³+eH Cc+(HK+eH)ec.              (P18)

The three terms respectively pay the full complementary background,
all lift apertures and their spread, and the coefficient/load/Gram
change. Indeed the EXACT physical difference is

 εphys=Obs[(v_h-U_Cδ)+(Hhat_h-H_n)c_n
                                    +Hhat_h(c_h-c_n)],
 ||εphys||Yplus≤Eplus(h).                              (P19)

No atom replacement, background deletion, fixed zero third coefficient
or sign assumption is used. Set ε0=εsrc-εphys. This is the complete
signed initial error in S8. The old R5 Δ concerns a different frozen
design; it remains unpaid there and is not equated to zero here.

Preserve all affc geometry, full complementary-inverse and root-box
thresholds. With its exposed-conormal error moduli E_q,1(h), E_q,2(h),
source chart constants λmin,r_s,CΨ,CX,r0,j_*, and the positive native
minimum Bmin, impose at the SAME h also

 h<hgeo, h max_Kβ|β_p|≤1/2, ΔG≤gK/2;
 all six-root contraction/complement thresholds;
 mouth diameters fit fixed caps, feedback diameter<(s³/k)/8;
 Eplus(h)≤min(tξ/2,s²ellη/32,s²ell/64,d_n/4);
 CΨ E_q,1(h)≤λmin r_s/64, E_q,2(h)≤1;
 CX E_q,1(h)/[Bmin min(1,s³/k)]
                           <min(j_*r0/32,j_*/32).       (P20)

The symbols on the right are the positive source/chart constants
furnished by affc proof §§5–7 at this fixed design. These are exactly
its same-root physical transfer tests, reproduced in ac6 proof §8.2;
none is replaced by a new tangent estimate. Each error modulus tends
to zero at fixed δ,n and routes, and the complete complement/root
bounds hold on an eventual positive interval. Consequently (P20)
and the native thresholds contain a positive interval. Select one
dyadic h in that interval. This is a finite positive-scale material,
not a limit material at h=0. P14–P20 prove S8.

All complete hidden fluid regions are included in the physical source
and inverse. The actual reference D* has channel radius
cD*=c_m h/k>0, reach rD*=c_m h²/k>0, and full inverse cap

 K_D*=C_design[1+2/(k gK t_h²)]<∞.                     (P21)

Its actual exposed q_D zeros and chart margins are furnished at the
same roots by P20. The constants may deteriorate badly with n,h.
After they are declared, they impose no further accuracy restriction
on n or h, because the executed step has zero inner perturbation.

## 6. Independent class data and the actual first return

Define the five predicates of S BEFORE the update. To make their
q-chart test explicit, in each marked reference chart use real
coordinates z centered at an actual zero, Q*(z)=(Re q_D*,Im q_D*).
Let λ*>0 be the smallest singular value of DQ*(0). Choose a disk
of radius r*>0 with ||DQ*(z)-DQ*(0)||≤λ*/4. Require the pulled
Q of a candidate D to have derivative error <λ*/8 and value error
<λ*r*/16 there. The map z↦z-[DQ*(0)]^-1Q(z) has derivative norm
≤3/8. On the disk of radius r*/2 its center displacement is <r*/16;
it maps that disk strictly into itself. Thus there is an actual
unique zero in that disk. Replacing Q by Q-w shows its image contains
|w|≤λ*r*/16. Singular values are ≥5λ*/8 and the Jacobian absolute
value is ≥(5λ*/8)²; inverse-chart derivatives follow by differentiation.
For example the fixed q-image annulus
λ*r*/64≤|w|≤λ*r*/32 lies strictly in this image disk. Its pulled
annular support has actual |q_D|≥λ*r*/64, with the reference winding
orientation preserved by the nonzero Jacobian and continuous perturbation.
Thus both the zero chart and a positive-width nonzero-q annulus are
actual field margins; neither is a prescribed conormal profile.
Take a finite minimum of the strict tolerances over all marked disks.
This gives the specified next-use chart margins in actual current q.

The geometric envelope permits full independent inner and outer maps.
It does not require the new D to remain in a housing or satisfy the
source representation. A general D in C is tested through its actual
complete own-exterior problem. During S7, D=D*, its fields, six roots,
charts and all source parameters are unchanged. The pair weak operator
is A_D*⊕A_b with perturbation 0⊕(A_b-A_0). Therefore its inverse is
bounded by max(K_D*,K_B) and its perturbative inverse condition involves
only A_0^-1(A_b-A_0). The large inner norm is retained, with zero factor
for its actual perturbation; it is not dropped from the pair.

Take ANY input of C, with v=||V_b||X, e=||R||X,
θ=(R,V_b)_R/(ev)>μ and a=τθe/v. The reserves imply the entire path
b+λa f lies in the paid outer chart and keeps gap >δ/2. Let
R_λ=R-λaV_b+N_λ. Then ||N_λ||X≤Mλ²a² and

 ||R-λaV_b||X²=e²-λτ(2-λτ)θ²e²≤e².

Since Mτe/v_-²<1/16, ||N_λ||≤λ²τθ²e/16. Keeping both cross and
square terms gives

 ||R_λ||X²≤e²-λτθ²e²
       [2-λτ-λ/8-λ³τθ²/256]≤e²-λτθ²e².              (P22)

The bracket is ≥1 for λ,θ≤1 and τ=1/4. Also
e+≥e-av-||N_1||≥(3/4-1/64)e=47e/64. Thus the entire path maximum
is its original residual, and its final norm is ≤sqrt(1-τμ²)e.
This is full-X net decrease without a pre-offset, retuning or reset.

For the ACTUAL selected seed S8 implies

 (15/16)s²ell≤e0≤(17/16)s²ell,
 θ0≥15η/17,          e0≤17e*/128<e*/4.                 (P23)

Initially b=0, gap≥δ. At the output, a≤τe0/v_-, and S6 gives
||af||C6<rB/256 and aF_0<δ/256. Hence gap>15δ/16. Both state
and next-use geometry tests hold with the SAME constants, since

 ||af||C6+2e+F_6^+/v_-≤(τ+2)e0F_6^+/v_-<rB/2,
 gap+-2e+F_0^+/v_-≥δ-(τ+2)e0F_0^+/v_->δ/2.           (P24)

The two response reserves follow from e+≤e0<e*. The uniform complete
outer inverse/H⁴/conormal and v tests follow from §§3–4. Every inner
test is unchanged. The error is positive by P22. It remains to test
the NEW response angle, not to reuse the old one.

Let A0=(R0,V0)_R, ΔV=Va-V0, N=R+-R0+aV0. The exact identity is

 (R+,Va)_R=(1-τ)A0+(R0-aV0,ΔV)_R+(N,V0+ΔV)_R.        (P25)

The first error divided by A0 is at most Lresp τe0/v0²<1/16.
Also ||Va||/v0≤17/16. The second divided by A0 is at most
(Mτe0/v0²)τθ0(17/16)<17/1024<1/16. Therefore
(R+,Va)_R≥5A0/8 and

 θ+≥(10/17)θ0≥150η/289>η/2>μ.                         (P26)

All five independent tests have now been checked at the initial and
actual output states. This supplies first return, not an invariant
all-input or all-iteration theorem. It includes the actual new normal,
area, field and response through P6,P10,P11.

## 7. Actual damping and positive output optical moment

The SAME selection already made also gives the sharper full-source
comparison D0=R0/t-V0 with ||D0||Yplus≤3ξ: one ξ for Wδ-Z, one
for Z-V0, and one for the complete ε0/t. Thus

 c:=a/t=(1/4)[1+(D0,V0)_R/v0²],
 3ξ/v0≤3/127<1/3,         1/6≤c≤1/3.                 (P27)

In particular the executed amplitude is positive, and P15 gives
a≤t/3≤a_nc. By P3–P5 its output is not centrally symmetric or an
affine image of B0. This uses the ACTUAL amplitude selected from full X.

P15, S5 and P27 yield
||N/t||Yplus≤M c²t≤ξ and ||Va-V0||Yplus≤Lresp ct≤ξ. Consequently

 R+/t=(1-c)V0+E,       ||E||Yplus≤4ξ.                  (P28)

The FF4 L² norm is bounded by Yplus, so, with p0=||F_V0||L²,

 Re〈F_R+/t,F_Va〉
 ≥(1-c)p0²-(1-c)p0ξ-4ξ(p0+ξ)
 ≥(2/3)p0²-5ξp0-4ξ²
 ≥p0²/2≥pF²/3.                                       (P29)

For the last two comparisons use ξ/p0≤1/127 and
p0≥127pF/128. This calculation is in complete L² FF4, not the
annular or angular-derivative part of X. Full X is used independently
to fix c; its angle alone would not establish P29.

The full Dirichlet-to-FF4 operator T_+ has smooth separated kernel;
its physical-area adjoint is therefore well defined on L²(S²).
For the real current normal profile f_a, the definition of the
complex adjoint gives

 ∫∂B+ bopt f_a dS
 =2γopt Re〈F_R+,T_+(q_+f_a)〉L²(S²)
 =2γopt Re〈F_R+,F_Va〉≥(2γopt/3)t pF².                (P30)

Using P13 and e+/t≤v0+4ξ≤x+5ξ<2x, physical-area Cauchy–Schwarz
now gives

 ||bopt/e+||L²≥(2γopt t pF²)/(3e+ C_f)
                         ≥γopt pF²/(3x C_f)>0.         (P31)

No strong-range theorem or profile inverse occurs in this derivation.
The normalized bopt also has finite bounds at every fixed derivative
order: write T*F(y)=∫conj(K_F(ω,y))F(ω)dω. The complete moving
Poisson/FF4 kernel derivatives on this fixed outer profile interval
are bounded by the inverse, collar estimates and indexed-plane loads
of §§3–4 (the indexed planes are mathematical kernel tests only).
If K_j bounds their Cj_y(L²_ω) norms and Q_j bounds q_+, then

 ||bopt/e+||Cj≤2γopt C_j Σ_(i=0)^j Q_i K_(j-i),         (P32)

because ||F_R+||L²/e+≤1. Physical chart conversion is included in C_j.
All these are finite forward constants; no scalar correction is
executed or assigned an affordable nonlinear budget here.

## 8. Effective geometry and a separately paid complete-inner motion

Since a>0 and f is analytic nonzero, the unique normal height af
does not vanish on any open patch. Thus the actual first output
retains no open portion of the original torus. Together with P4–P5
this proves the required outer geometry statements at an accessible,
qualified state, not only somewhere in a declared envelope.

At either qualified state choose a complete two-sided collar of ∂D*
of width ρD<min(rD*/8,δ/64,1/(4k)). Define the ambient field
H_D(y+zν_D*(y))=χ_D(z)ν_D*(y), equal to zero off the collar, and
let T_j=||H_D||Cj<∞. Its support is inside44/k. The real map
Ξ_σ=I+σH_D moves the ENTIRE inner wall outward and is applied
only to D*. The matrix calculation of §3 on the COMPLETE inner
fluid gives

 ||A_D,σ-A_D,0||≤cD σT_1,
 ||Obs(U_ΞσD*-U_D*)||Yplus≤C_Dfor σ,
 ||q_ΞσD*∘Ξσ-q_D*||C1≤C_Dq σT_6,                     (P33)

on its reference regularity ball, provided K_D*cDσT_1≤1/4.
For example C_Dfor=(4/3)C_Dobs K_D*² cD T_1||ℓp,D*|| is valid.
The actual inverse is ≤(4/3)K_D*<2K_D*. C_Dq is obtained by the
complete H⁴ difference estimate and P11 with the actual inner
geometry. Reach and tube-clearance stability supply positive
εDgeo,εDreg from the same normal-coordinate/separated-pair proof.
Normal, physical-area, full map/inverse and regraph costs follow
P6,P12 with the actual T_j and are ≤C_D,j σ at every fixed j.

Let e_b be the actual residual of the starting qualified state.
Choose one σbar>0 satisfying

 σbar T_1<1/4, K_D*cD σbar T_1<1/4,
 σbar T_6<εDreg, σbar T_2<εDgeo,
 C_Dq σbar T_6<εq/2, σbar<δ/128,
 C_Dfor σbar<μ e_b/16,                                (P34)

and each of the finitely many strict geometry/reserve slacks divided
by its finite variation bound. Each right side is positive AFTER
the fixed h has been chosen, so a positive σbar exists without
altering h,n,δ or f. All hidden-fluid inverse costs are included;
σbar may be extremely small. V_b is unchanged, and the new angle
is at least (η/2-μ/16)/(1+μ/16)>μ. The residual remains positive,
is <e*, and has maximum ≤(1+μ/16)e_b. Thus the entire additional
inner path lies in the SAME C with its own paid budget.

The native seed has an exposed open patch of Γδ away from its finite
mouths and protected control patch. There its material normal is
the housing normal. Any positive σ gives material outside closure
Cδ at that patch. Since Cρ⊂Cδ for ρ∈[δ,2δ], the deformed material
is contained in none of those housings. This proves the stated finite
release from that exact containment predicate. It proves no arbitrary
macroscopic crossing of a known nonzero-field region. For a future
fixed-outer architecture its separate migration requirements remain.

Every prescribed smooth ordinary full-wall velocity also has a positive
local interval at these states: repeat the same complete inverse and
strict-slack estimates with its finite extension seminorms. This is
availability of controls, not an inverse for arbitrary residual targets.

## 9. Quantifiers, costs, and what has not been transferred

The choice order is
fixed k,d,B0,p,θ*,Z → x,pF,ξ,ε → one fε,N,m,κ,f → complete outer
geometry/PDE constants and a_nc → δ,L,η,e* → finite even n and all
rows/routes/source boxes → positive h and SAME six roots → actual
inner margins and the independent class → its first physical step.
The pre-h list P15 has strictly positive fixed right sides. The
post-design list P20 has vanishing moduli at that fixed design. Inner
costs declared after h do not feed back into P15 or e*. P34 is a
separate available positive inner motion, whose size is allowed to
depend on h. These facts resolve the parameter intersection for
this finite first return and divisor; they do not pay a later inverse.

The source construction uses the full accepted affc physical theorem
at τsrc=0. Its six-control source costs, positive radius/reach, fixed
source-box constants and every fixed smooth reference seminorm are
retained. The executed outer costs are C_geom,j|a| and
C_field,j|a|, with recipes P6–P12. Executed inner costs are zero,
while its whole inverse P21 remains. P33–P34 price the separate
complete-inner freedom. No infinitely many new source choices are
hidden behind the phrase 'every fixed j'. The precise dependency
table is in PARAMETER_COST_LEDGER.md.

The old ac6 theorem fixes a special odd f. Its proof §§5–9 motivates
the argument, but no statement of arbitrary-full-profile first H
was borrowed from it. Sections3–8 above rebuild the generic portions
for the actual new f, and §§1–2 replace the special pairing argument.
The old fixed-profile common deep-domain fact 60541c9bdc0832e4 is
not a premise. Only the original W0 is used to build the initial
source. All changed-outer PDE comparisons occur in the paid exterior
observer or actual own-wall collars. No extension into the shell,
cavity or all of G_D is asserted.

The new optical divisor does not establish applicability or affordability
of a strong augmented-range theorem at this new pair, or bound its inner
inverse, continuation exponent, carrier frequency, compensator price,
full nonlinear budget or renewed residual. The separately assigned
ordinary outer scalar correction AFTER this prefix is not duplicated.
The old R5 exact signed discrepancy is untouched. No invariance,
summability or exact distinct equal-FF4 endpoint follows here.

The final coordination update reports a separately accepted strong-X
range/conditional-price consumer a29d2dae13ff679c. Its native content was
not fetched or used here; that update changes no mathematical premise
or scope of this packet and gives this worker no gate permission.

This completes the AUTHOR argument for the single proposition S.
Independent whole verification is still required for promotion to a fact.
