# closurephase R6 — complete initial optical qualification

execution_backend: PHAROS. AUTHOR_RESEARCH_UNVERIFIED; fact_id=null.
One new INITIAL design, not a change to the old frozen ac6 pair.
One whole S/P with complete source, cost, quantifier and reading ledgers.
No native gate. Plan finding242c0ff5ed0b9f9c.

<!-- BEGIN S.md -->
# A new initial physical first return with a positive optical divisor

execution_backend: PHAROS. Worker closurephase, round R6.
Status: AUTHOR_RESEARCH_UNVERIFIED. One whole proposition with its internal
proof. No fact_submit, new gate, or automatic successor is authorized.
This is a new INITIAL design; no previously qualified physical pair is changed.

## Physical objects and the full source

Fix k>0 and d in S² before choosing materials. The only physical incident
field is p(x)=exp(ik d·x), with coefficient one. A legal CB material is a
nonempty bounded path-connected open subset of R³ with compact connected
embedded one-sided C∞ complete boundary and connected own exterior.
For such E, U_E=p+s_E is the actual complete sound-soft field on
G_E=R³\closure(E). Material normals point into G_E. For every outgoing w,
w(rω)=exp(ikr)F_w(ω)/(4πr)+O(r^-2); F_w is its COMPLETE complex FF4.
Write w^∞=F_w/(4π) only in the source/Gram formulas below.

In coordinates with e3=d put R=32/k, r=8/k,
B0={(sqrt(x1²+x2²)-R)²+x3²<r²}, Σ0=∂B0,
Y0(θ,φ)=((R+r cosθ)cosφ,(R+r cosθ)sinφ,r sinθ),
J0(θ)=r(R+r cosθ). Let ν0 be its material normal and q0=∂ν0 U_B0.
The observations, fixed before any choices, are

 X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C)⊕H²(S²;C).

Obs records the field on the indicated annulus and its complete FF4.
Each Cartesian multiindex through order two occurs once. The sphere norm
uses function, covariant gradient and Hessian with ordinary physical area.
Inner products are conjugate-linear in the first entry; (u,v)_R=Re〈u,v〉.
Restriction Yplus→X has norm at most one. C^j wall norms are the maximum
of covariant derivatives through order j; finite chart conversions are paid.

For a positive gap δ in the original actual inward-continuation collar,
Cδ is the torus with minor radius r-δ, Yδ=Y0-δν0, Γδ=∂Cδ and
Jδ(θ)=(r-δ)(R+(r-δ)cosθ). Let W0 be that original continuation and
gδ=W0|Γδ. Eδ is the complete outgoing exterior Dirichlet solver on Cδ;
Pδ,y is its Poisson column per unit PHYSICAL area. At δ=0 these refer to B0.
For a three-column map H, define b(H)=4πH^∞(-d), G(H)=(H^∞)*H^∞ and
ρ(H)=-Im(c0*b(H))/(k||H^∞c0||²), where c0=(1,i,0)^T.
Stars on vectors or operators denote the Hermitian adjoint.

Use the prospective θ* of fact_id 34fbf721b9d4334b, selected from q0
before δ. It obeys Im(conj(q0(θ*))q0'(θ*))≠0 and q0(θ*+π)≠0.
Put θb=θ*+π, y=Y0(θb,π), yδ=Yδ(θb,π), J=J0(θb),
gvecδ=(Re gδ,Im gδ,cosφ), Hδ0=Eδ gvecδ, Fδ0=(Hδ0)^∞,
Eδ0=||Fδ0 c0||², and

 Dδ=Jδ(θb)Pδ,yδ gvecδ(yδ)^T,
 rδ={-Im(c0*b(Dδ))-2k Re〈Fδ0 c0,Dδ^∞c0〉}/(k Eδ0),
 Lδ=Dδ c0+rδ Eδ gδ.                                      (S1)

Dδ is a source map, not an obstacle. All three columns, full Gram, original
linked plane load and real passive term are retained. Set Q=E0 q0,
gQ=||Q^∞||²>0, Λ0 the material-outward exterior DtN, and

 r*=J/(k gQ){Im(conj(q0(y))(Λ0q0)(y))
             -2k Re[q0(y)〈Q^∞,P0,y^∞〉]},
 Z=-J q0(y)Obs P0,y-r* Obs Q,
 Wδ=δ^-1 Obs Lδ.                                        (S2)

Fact_id 34fbf721b9d4334b gives real r*, a nonzero half-turn-odd part of Z,
and ||Wδ-Z||Yplus≤C_L δ on a positive initial interval. It gives the
complete continuum Gram scaling diag(δ²,δ²,1), not a δ-uniform inverse.
Define x=||Z||X and pF=||F_Z||L²(S²). The proof establishes
0<pF≤x before any approximation tolerance is chosen.

## One finite profile and its pre-source constants

Let ξ=pF/128 and ε=pF/(384x). From the ONE real analytic profile
fε of fact_id 34fbf721b9d4334b, form a product-Fejer approximation fN
of a single finite degree N with response error ≤ξ/3. Its initial
analytic-profile response error is also ≤ξ/3. Choose an odd integer
m>max(N,2) and a positive κ with κ K_A≤ξ/3, where
K_A=∫Σ0 ||q0(z)Obs P0,z||Yplus dS_z. Fix

 f=fN+κ cos(mφ),       V0=Obs E0(q0 f),
 ||V0-Z||Yplus≤ξ,      v0=||V0||X≥x-ξ>0.               (S3)

The profile is real and is chosen ONCE, before δ,n,h. For every fixed j,

 F_j:=||f||Cj≤F_j^34(ε)+κ A_j(1+m)^j,                  (S4)

where F_j^34 is the explicit native bump/heat bound and A_j is the
fixed angular-to-physical norm conversion. This charges the added mode
at every order. It consumes part of (S3)'s error allowance and is not
removed from later constants. f is analytic, nonzero and has no open
zero patch. No parity projection of the full source is made.

Fix a complete collar of Σ0 inside radius41/k, with normal cutoff χ=1
near its middle. For a real smooth height b put
Ψ_b(y+zν0(y))=y+zν0(y)+χ(z)b(y)ν0(y), B_b=Ψ_b(B0), and extend by I.
P constructs a radius rB>0 with complete inverse bound K_B, reach
rout>0, physical surface Jacobian ≤4, and fixed pulled H⁴ field and
C¹ actual-conormal bounds H_B,Q_B on ||b||C6≤rB. These constants,
all higher fixed-order cost recipes and the following M,Lresp precede δ,n,h:

 f_b(Ψ_b y)=f(y)ν0(y)·ν_b(Ψ_b y),
 V_b=Obs E_Bb(q_b f_b),        q_b=∂ν_b U_Bb,
 ||R(D,B_(b+u f))-R(D,B_b)+u V_b||Yplus≤M u²,
 ||V_(b+u f)-V_b||Yplus≤Lresp |u|,
 3v0/4≤||V_b||X≤5v0/4.                                (S5)

Here R(D,B)=Obs(U_B-U_D), and D is unchanged in this formula. The current
normal and physical area, not reference substitutes, occur in V_b.

There is also a pre-δ number a_nc>0 such that B_(u f) is not centrally
symmetric, hence is not ANY invertible affine image of B0, for
0<u≤a_nc. It follows from a positive odd centered harmonic volume
moment, with its second-derivative bound paid in P. It is not an
assumption about an affine family or a new deep continuation domain.

## The independent five-input class and rule

Choose δ>0 so the source phase-point conditions hold, C_Lδ≤ξ, and all
original collar/housing hypotheses hold. Freeze L=Obs Lδ, ell=||L||X,
η=(L,V0)_R/(ell v0)>0, μ=η/8, τ=1/4, v_-=v0/2, v_+=2v0,
F_j^+=max(1,F_j), C*=max(1,M,Lresp), and

 e*=min{1,v_-²/(64τC*),rB v_-/(64F_6^+),
                    δ v_-/(64F_0^+)}.                 (S6)

One finite even source grid n and ONE positive h are then chosen by
the finite inequalities in P, including all native source/root/chart
conditions. Write s=2π/n, t=s²δ, D*=the resulting actual inner material.
After h, declare its full inverse cap K_D*, positive reach rD*, positive
marked channel lower radius cD*, and actual conormal-zero chart tolerances.
These do not alter the already fixed outer constants or demand smaller e*.

The geometric envelope consists of independent smooth ambient maps of
D* and B0, identity outside44/k with displacement <1/k and finite map
and inverse seminorms of every fixed order. Its images must be strictly
nested legal CB materials. The two maps are not identified. Define C by
the following five tests, with constants fixed BEFORE executing any step:

1. B=B_b, ||b||C6<rB/4; complete outer inverse ≤K_B and pulled field/
   actual-conormal bounds ≤H_B,Q_B. Every higher fixed seminorm is finite.
2. D is an independent image of D*, has reach >rD*/2, all marked channel
   clearances >cD*/2, full pulled inverse <2K_D*, and the actual pulled q_D
   satisfies the fixed value/C¹ tests around each marked reference zero.
   P gives the singular-value and image-disk margins explicitly. All
   complete field/map seminorms needed at a fixed order are finite.
3. gap=dist(∂B_b,closure D)>3δ/4; full geometry is inside44/k, with all
   CB connectedness conditions and strict distinction.
4. For ACTUAL R,V_b: 0<e=||R||X<e*, v_-<||V_b||X<v_+, and
   θ=(R,V_b)_R/(e||V_b||X)>μ.
5. ||b||C6+2e F_6^+/v_-<rB/2, gap-2e F_0^+/v_->δ/2,
   Mτe/v_-²<1/16, and Lresp τe/v_-²<1/16.

Neither successful updates nor source representability defines C. For
each input in C the ordinary rule uses its current actual fields:

 a=τ(R,V_b)_R/||V_b||X²>0,
 D_λ=D,    B_λ=B_(b+λa f),       0≤λ≤1.                (S7)

## The one simultaneous initial construction and conclusion

There exists one choice in the stated order such that the full affc
finite three-source design at this NEW δ,θ*, finite even n and positive h
has all original real rows, routes, literal positive tube radii, full
complementary field, original load, all Gram entries, actual three
coefficients and SAME six real roots. Its actual initial residual obeys

 R0=t Wδ+ε0=s²L+ε0,
 ||ε0||Yplus≤min(tξ,s²ell η/16),    s²ell≤e*/8.          (S8)

ε0 is the signed finite-source error minus the signed complete physical
transfer error. P prints both exact representations and bounds every
piece. No old R5 discrepancy is discarded or imported as a premise.

The initial pair and its first actual output (D*,B_(a f)) pass the SAME
five tests, with θ0≥15η/17 and θ+≥150η/289>η/2>μ. The complete path
uses the original actual e0 before any preprocessing and satisfies

 ||R_λ||X²≤e0²-λτθ0²e0²,
 max_λ||R_λ||X=e0,    47e0/64≤e+≤q e0,
 q=sqrt(1-τμ²)<1.                                     (S9)

q is fixed before n,h and target precision. The rule has the same
decrease/nonzero estimates for any eligible input; universal repeated
return to C is not asserted. At the selected input its actual amplitude
c=a/t lies in [1/6,1/3] and a≤a_nc.

For every fixed j, the entire outer ambient and inverse displacement,
path length, physical normals/areas and reciprocal areas, regraph maps,
and pulled complete material-field/conormal differences are ≤C_j|a|,
with the finite recursive prices in P and the cost ledger. The executed
inner geometry, own field, roots and channel radii are exactly unchanged,
so their displacement/variation costs are zero. Their COMPLETE inverse
is still retained: pair inverse ≤max(K_D*,K_B). All channels have radius
≥c_m h/k, inner reach ≥c_m h²/k and outer reach ≥rout. The path gap is
>15δ/16. The constants need not be moderate or uniform in the design.

At B+=B_(a f), put Va=V_(a f), R+=R(D*,B+), e+=||R+||X,
γopt=k/(16π²), and let T_+ be the complete Dirichlet-data-to-FF4 map.
Its adjoint uses physical-area L²(∂B+) and ordinary-area L²(S²). Define

 bopt=2γopt Re(q_+ conjugate(T_+*F_R+)),
 C_f=2||f||L²(Σ0)>0.

Then the ACTUAL output and ACTUAL transported response satisfy

 Re〈F_R+,F_Va〉L²(S²)≥t pF²/3,
 ||bopt/e+||L²(∂B+)≥βopt:=γopt pF²/(3x C_f)>0.        (S10)

Every quantity on the right is fixed before δ,n,h. All fixed derivative
norms of bopt/e+ have finite current-outer forward bounds; no inner
inverse or augmented-range theorem is used to obtain (S10).

The actual first output is not an affine image of B0 and retains no open
piece of Σ0. From either qualified state a separately priced, positive
ordinary outward motion of the ENTIRE inner wall stays in the same C
and crosses the original exposed housing. Thus this class is not confined
to D⊂Cρ for ρ∈[δ,2δ]. This is a finite available inner motion, not part
of (S9) unless its own budget is added, and not a macroscopic corridor.

No common deep domain is inherited from fact_id 60541c9bdc0832e4, whose
profile is different. No old frozen optical divisor, strong augmented
inverse, phase correction, post-prefix scalar correction, invariant
iteration, summable trajectory or exact equal-FF4 pair is claimed.
The new proposition remains AUTHOR until independent whole verification.

<!-- END S.md -->

<!-- BEGIN P.md -->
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

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# R6 result and remaining scope

execution_backend: PHAROS. AUTHOR_RESEARCH_UNVERIFIED / CHECKPOINT.
Route worth continuing: YES for independent whole review of this initial
qualification. No native gate was called and no new fact was established.

The complete S/P argues that one NEW finite positive-scale physical
design admits its first ordinary outer step with full-X net decrease,
finite complete costs, return to the same independent five-input class,
and a positive normalized optical divisor at the ACTUAL first output:

 Re〈F_R+,F_Va〉L²≥t pF²/3,
 ||bopt/e+||L²(∂B+)≥γopt pF²/(3||Z||X·2||f||L²(Σ0))>0.

The parameter intersection is explicit: optical tolerance from pF/||Z||X
first, then ONE real finite Fourier profile and all outer constants,
then δ, one finite even n, and ONE positive h at the SAME full six roots.
The complete passive even source, linked load, all Gram entries, physical
third coefficient, complementary field and aperture/rounding errors stay.
The actual full-X damping has a/t∈[1/6,1/3].

A new added detail pays nonaffinity: a small odd azimuthal mode above
the Fejer degree has an explicit optical-error debit and every fixed-j
cost. It gives a positive odd central volume moment on a fixed positive
amplitude interval. The output is therefore not any affine image of B0.
Its analytic nonzero height retains no open old torus patch. A separately
priced complete-inner motion crosses the old exposed housing while
remaining in the same class; it is not included in the outer-step budget.

The generic forward, normal/area, source/selection, class and first-return
arguments are rebuilt for the new full profile. The old ac6 theorem's
special odd profile and native60541's exact-profile deep domain are not
silently substituted. No changed-outer inward continuation is needed.

This is an author proposition, not accepted mathematics. It supplies no
old frozen divisor, strong augmented inverse, post-prefix scalar step,
phase affordability, invariant class, summable trajectory or exact CB
pair. The full signed discrepancy of old R5 remains untouched. The
recommended next step is independent WHOLE review of this S/P and its
source/quantifier ledger; later scalar/budget research remains separate.

<!-- END RESULT.md -->

<!-- BEGIN PARAMETER_COST_LEDGER.md -->
# Complete selection, source, and per-body cost ledger

AUTHOR_RESEARCH_UNVERIFIED. The formulas in S/P, not this table alone,
are the mathematical candidate. All constants refer to the same newly
chosen design. No uniformity across arbitrary k,d, gaps or h is asserted.

## Selection order and finite intersections

| Stage | Fixed data | Required payment and later dependence |
|---|---|---|
| 0 | k,d, coefficient-one p, B0, complete X/Yplus, θ*, full Z including r* | Native34 supplies full small-gap source. Native edce zero-FF argument gives pF>0. No source grid or physical h has been selected. |
| 1 | x=||Z||X, pF, ξ=pF/128, ε=pF/(384x) | ε uses the ACTUAL complete L² FF4 signal. Three response-error slots of ξ/3 pay analytic profile, Fejer conversion and added nonaffinity mode. |
| 2 | One fε, finite N, odd m>max(N,2), κ, f | P1–P2 fix N using the full kernel norm K_A and D1. κ=min(1,ξ/[3(1+K_A)]). The SAME f has F_j≤F_j^34(ε)+κA_j(1+m)^j for every fixed j. No fixed-degree claim as ε→0. |
| 3 | Outer collar/cutoff, rB,rout,K_B,H_B,Q_B,M,Lresp,Cmix and all fixed-j recipes | Entire outer weak inverse, all sphere harmonics, matrix derivatives, full observer and collar bounds. Independent of δ,n,h. Moment derivative d_m>0 and finite Q_m give a_nc>0, also pre-source. |
| 4 | One δ>0, L,ell,η>0, μ=η/8, e* | δ below the native34 interval, original collar/phase restrictions,1/(2k), and C_Lδ≤ξ. All four entries of e* in S6 are positive. No δ-uniform Gram inverse is assumed. |
| 5 | One finite even n≥max(8,Nsrc), s=2π/n,t=s²δ | P15: s≤1; max(1,Csrc)s≤min(ellη/32,ell/64,δξ/2); s²ell≤e*/8; tC*≤ξ; t≤a_nc. Every RHS precedes n,h. |
| 6 | Actual rows, endpoints, feedback, routes, lengths, protected controls, source boxes, gK,d_n | All n² channels retained. Directions nonzero/distinct; positive mutual and unintended-wall clearances. Whole original Gram/load and passive quotient. Constants may be very large or small at this fixed n. |
| 7 | ONE positive h, SAME six roots | All original complement/root/geometry/source-chart thresholds plus P20. Eplus(h)≤min(tξ/2,s²ellη/32,s²ell/64,d_n/4), and every exposed q-chart transfer condition. Finite intersection contains a positive interval at fixed design. No transfer modulus is differentiated. |
| 8 | Actual D*,K_D*,rD*,cD*,q-chart tolerances and fixed class C | Declared after h, before update. Their size does not modify outer e*, M or Lresp. No accuracy threshold is chosen using an output. |
| 9 | Actual a=(R0,V0)_R/(4v0²) | Proven a/t∈[1/6,1/3], so a≤a_nc. No external choice of a substitutes for this actual full-X damping. |
| 10 | Available inner-motion size σbar | A separate positive finite min in P34 after h; no return to previous selections. Not executed in the outer-step residual comparison. |

All first-stage minima have positive entries from actual outer data. All
stage-7 errors tend to zero on the frozen boxes. The large inner inverse
does not create a hidden cyclic restriction because its executed
perturbation is identically zero. This resolves THIS prefix's intersection,
not a later two-wall inverse/phase/compensator budget.

## Exact source debit, including all coefficients

At τsrc=0 retain the native real rows (real perturbation total≤s^8),
removed p0 row and fixed horizontal feedback row; their complete
finite columns are H_n, with G_n=(H_n^∞)*H_n^∞ and
b_n=4πH_n^∞(-d). The real passive ρ_n and full symmetric A_n obey
(A_n-ikG_n)ρ_nc0=b_n, including row3. The continuum leading Lδ is
Dδc0+rδEδgδ with rδ's COMPLETE load/Gram quotient S1.

Physical row p has β_p=μch^-1 log(|row_p|/
[γcell sqrt(3/(4π))ell_p³]), radius ell_p h(1+hβ_p)/k>0, and the
original h²/(100k) rounding. μch and γcell are the positive disk and
full entrance/exit constants of native affc. The actual cavity has all
three original modes and all six original quadratic tuning controls.

At Re Z_h=t_h²A_n, t_h=h³exp(-μch/h), the original physical identities are
Z_h=Re Z_h-ikG_h, G_h=F_h*F_h, b_h=4πF_h(-d), Z_hα_h=b_h,
U_D*=w_h^phys α_h+v_h^phys. P17 is this identity normalized by t_h,
not a substitute scattering problem. The complementary field cancels
the full lift volume forcing as in native affc.

The signed residual is exactly
R0=s²L+εsrc-εphys, with
εphys=Obs[(v_h-U_Cδ)+(Hhat_h-H_n)c_n+Hhat_h(c_h-c_n)].
P18 keeps background h³, aperture mass/spread of all three columns,
Δb, ΔG including cross terms, and the actual c_h,3. No signed term
is set to zero by an upper-bound estimate. The shrinking continuum
δ² Gram block and the finite gK remain in their respective prices.
This is a new design; the old R5 signed Δ is neither reduced nor deleted.

## Per-body and all-fixed-order cost table

| Object | Price and lower margin | Dependence / scope |
|---|---|---|
| Reference source geometry | Channel radius≥c_mh/k, complete reach≥c_mh²/k; all route clearances positive; full defining function gradient≥c∇>0 | Native affc proof §8, literal rounded mouths. h,n fixed once. |
| Source reference smoothness | Finite wall coefficients E_wall,j(h) from the complete defining functions and finite cutoffs; normal/area reciprocal derivatives from product rules and c∇ | Powers of h^-1 and h^-2 from tubes/rounding remain. No common Gevrey assertion. |
| Full inner inverse | K_D*=C_design[1+2/(k gK t_h²)] | Includes full complementary block, retained resonances, cavity, every channel and hidden fluid. |
| Full inner field at fixed j | Native recursion K_(r+1)(h)≤C_r(E_wall,r+2(h))[K_r(h)+K_D*], starting at H¹ inverse | Finite for each fixed r; these are actual own-fluid/collar bounds. |
| Inner q charts | Derivative singular value≥5λ*/8, image radius≥λ*r*/16, area Jacobian≥(5λ*/8)² under P6 tests | λ*,r* come from actual SAME-root q_D*. Higher inverse-chart derivatives use the inverse differentiation recurrence. |
| Executed inner motion/field/tuning | Exactly ZERO displacement, path length, root change, field or q change | D*'s own scattering problem is unchanged by an independent outer map. Its norm K_D* is retained. |
| Complete outer inverse | ≤K_B=2κ0; actual preliminary inverse≤4κ0/3 | Matrix perturbation bound κ0 c_A rpre≤1/4; all sphere modes retained. |
| Outer material/shape response | H*=(2K_B³(c_1F_1)²+K_B²c_2F_1²)||ℓp||, M=max(1,CobsH*/2), Lresp=max(1,CobsH*) | New full profile f, including κ,m. Actual normal f_b and scalar q_b from P10–P11. |
| Outer ambient map | ≤E_j F_j |a|; inverse and its path length from P12 | Fixed complete collar; higher order needs the actual higher F_i. |
| Normal/area/reciprocal area | ≤C_geom,j |a|, by P6 and P12; physical area factor≤4 | Positive reference coordinate and determinant margins enter denominators. No flat-area identification. |
| Regraph and coordinate changes | ≤C_re,j |a| on intermediate-wall normal projections | Complete outer reach rout and inverse singular values pay first order; P12 pays all higher orders. |
| Pulled outer field/conormal | ≤C_field,j |a| in stated H^(j+4)/Cj collars | Complete H¹ inverse plus coefficient difference, tangential/normal induction, trace. No derivative of small-h transfer. |
| Pair inverse | ≤max(K_D*,K_B) | Actual perturbation 0⊕ΔA_B; no coupling invented between independent own exteriors. |
| Complete executed geometry | gap>15δ/16, outer reach≥rout, inner channel/reach unchanged, geometry inside44/k | All CB topology preserved, strict nesting ensures distinction. |
| Original residual budget | max e_λ=e0, 47e0/64≤e+≤sqrt(1-μ²/4)e0 | No source-path preparation is executed. Original initial pair is the selected τsrc=0 material. |
| Optical witness | ||f_a||L²≤C_f=2||f||L², βopt=γopt pF²/(3xC_f)>0 | Physical-area adjoint and complete FF4; normalized fixed-j forward bounds P32. |
| Nonaffinity | M_m(a)≥a d_m/2>0; a≤a_nc | κ-mode cost and its response debit are included before δ,n,h. Not a parity-only assertion. |
| Available complete-inner release | ≤C_D,j σbar; full inverse≤4K_D*/3; residual max≤(1+μ/16)e_b | P33–P34 include K_D*² and q/geometry/reserve slacks. Separate finite branch, not charged as zero or executed inside S9. |

Since |a|≤τe0/v_-, each executed outer fixed-j cost is also bounded by
(τC_j/v_-)e0 with a finite pre-source constant. This is one finite
step's price, not a summed infinite trajectory. Higher-j finiteness does
not impose an uncountable/interdependent choice of n or h.

No price from the raw strong augmented-range R4 author packet enters
this table. Post-prefix ordinary scalar correction, inner range price,
phase carrier/compensation, renewed regularity, positive limiting scales
and exact full-FF4 equality remain outside the claimed intersection.

<!-- END PARAMETER_COST_LEDGER.md -->

<!-- BEGIN SOURCE_LEDGER.md -->
# Exact source, reading, and authority ledger

execution_backend: PHAROS. This records provenance and actual reading,
not an independent mathematical verdict. TASK.md was read first.
The current bounded no-gate/no-successor instruction controls this
round over the general worker's promotion and continuation defaults.

## Current direction and complete advice received

- TASK.md: complete R6 assignment, preserved in control/TASK.md.
- PROBLEM.md: complete original fixed physical problem and current
  direction, read in the displayed combined current-control output.
- OPERATOR.md: current opening through line90; historical remainder
  is not claimed freshly read.
- expert_guidance/GUIDANCE.md: operative opening lines1–70 restored
  in a bounded standalone display. An earlier1–160 combined display
  was oversized; its unseen historical material is not credited.
- PARALLEL24_COMMON.md and INTERFACE.md: complete current texts,
  including no researcher gate, no private-memory rule, current
  master X/Yplus and the exact-profile limitation of native60541.
  Historical interface wording does not negate native ac6's acceptance.
- Pinned PHAROS_LONG_TERM_TASK.md: entire text; its opening1–55 was
  restored separately after a combined display clipped a short part
  of the original-physics paragraph. Its §§8–9 were present in the
  main display. SOURCE_INDEX.md: relevant opening1–50 restored
  untruncated; its longer historical inventory is not claimed read.
  READING_LEDGER.json: complete. Older readers' proofs are not inherited.
- INITIAL_OPTICAL_QUALIFICATION_ADVICE.md: entire report. Its main
  first display contained §§1–6; the ending220–235 was restored
  separately. INITIAL_OPTICAL_QUALIFICATION_READ_HASH_LEDGER.md was
  then read ENTIRELY in a standalone bounded display. The helper's
  references and conditional R4 use remain attributed, not imported.
- FOUR_RETURNS_SYNTHESIS_1346.md and its complete directly linked
  FOUR_RETURNS_SYNTHESIS_1346_SOURCES/READ_LEDGER.md: entire texts.
  The three other underlying reports were not independently reopened.

## Native facts: complete retrieval and precise carrying reading

Five fresh fact_get calls requested proofs. All complete structured
objects are preserved in native/*.json. A later filesystem readback
compared each entire object, statement, proof and ordered predecessor
list with the actual tool result: all exact comparisons passed.
NATIVE_READBACK.json records these checks. Convenience S/P files are
documentary extracts; the structured objects carry exact native strings.

| Native fact | Fresh substantive scope and use |
|---|---|
| 34fbf721b9d4334b | ENTIRE statement and proof §5 (lines322–423 in the convenience copy). The accepted full-source formulas, nonzero odd part, limiting estimate, proper Gram scaling and real analytic profile/price are used at their original initial-small-gap scope. Its heat/bump/physical-area construction and derivative costs were read. The rest of its full proof was retrieved but not newly audited. |
| ac6edaca56e3ddfa | ENTIRE statement and ENTIRE proof §§5–9 through the scope conclusion, lines359–973. Generic complete inverse/transport, all fixed-order costs, five tests, return algebra, original full source/n/h intersection and complete-inner release were read. Its special odd profile is NOT changed by citation; those generic arguments are rebuilt for the new f inside P. Earlier special-profile proof sections0–4 are not claimed freshly read in full. |
| affc6ad13adab66d | ENTIRE statement (consecutive1–230 and231–end); complete proof §6 and §8 (435–575 and689–869). Literal source boxes, same-root transfer, full complement, all actual coefficients, geometry, inverse and all-order recurrences were read. Its accepted initial-source expansion and charts are consumed at τsrc=0; the source-path decreases are not executed as preparation. Earlier proof §§1–5 and §7 are used through the accepted statement and ac6's fully read carrying source passage, not claimed freshly audited end to end. |
| 9c6765dbbdd8695f | ENTIRE statement; complete proof I§0 (169–259), II.1 (872–1005) and II.2 (1006–1135). Complete inverse/all sphere modes, original load, full displacement ball and explicit collar regularity are carrying inputs. Rank, genericity, historical appendices and later pair conclusions are not new premises and are not claimed freshly reviewed. |
| edce6d1507222d53 | Complete proof §0, including direct zero-FF4 uniqueness and connected-domain continuation, lines1–112. Full statement/proof objects retrieved. The remaining statement and later proof are not claimed freshly read end to end; no later two-wall rigidity theorem is used. |

The accepted be009 and0344 physical construction enters through the
accepted whole native affc theorem and its read source/geometry proof.
There is no fresh separate whole-proof review claimed for those older
predecessors. No primary external theorem is newly invoked as a black
box. P's new Fejer, moment, matrix/normal, damping and optical arguments
are internal. External papers named inside native proofs remain those
facts' provenance, not new reading or an external_refs claim here.

## Memory and prior-author scope

Native gm_get fully retrieved main direction2f973271b33dd67b. Targeted
gm_search returned summaries of initial optical advice, frozen-divisor
failure and separate deep/source/phase lanes. Several broad initial
tool responses duplicated structured and textual payloads and were
truncated; only restored/explicitly displayed scopes above are credited.
Targeted fact_search preceded this proof and identified native34/ac6,
affc-related and exact-profile continuation scopes. No novelty claim
over the entire graph follows from these returned hits.

Own public R5 SOURCE_LEDGER.md and FINAL_CONTEXT_NOTE.md were read for
scope; the combined old ROUND_REPORT.md display was partial, not a
fresh whole review. The fixed-actuator power proof was not repeated.
Its exact signed Δ remains unpaid at that OLD frozen design. No
author finding, helper advice or other worker's private state is used
as a correctness source. The new plan finding is242c0ff5ed0b9f9c.

## Skills and recorded operational exception

The developer-listed query-memory, obtain-immediate-conclusions and
direct-proving SKILL.md files were read at their explicitly supplied
paths and applied. Their default fragment publication/verifier/local-log
instructions are superseded by the current complete-packet/no-gate/
no-private-memory task. No separate fragment was submitted or promoted.

There was ONE access mistake: initial recall read the tail of this
worker's own local_memory/notes.jsonl before the round-specific
no-private-memory restriction was enforced. It was not written, copied
into the packet, or used as a mathematical premise. No further private
memory was read or written. This exception was disclosed in commentary
and STATE_DELTA.json; the packet does NOT falsely claim zero private
access. No other worker-private memory was accessed.

No Goal tool, actor creation, gate/fact_submit, credential or account
operation, mathematical computation, external publication, physical
state change or automatic successor occurred. Document creation, JSON
parsing/equality checks, source navigation, byte copies and SHA-256
are documentary operations. Prior packets and all originals remain
unchanged. Current mathematical status is AUTHOR_UNVERIFIED.

## Final live-context comparison

TASK.md and INITIAL_OPTICAL_QUALIFICATION_ADVICE.md still matched their
read-time snapshots exactly. PARALLEL24_COMMON.md gained one two-line
14:43 prepend, reporting native a29d2dae13ff679c accepted for strong-X
range/conditional profile price; actual divisor/payment/implementation
remain qualified obligations. The entire new COMMON and its full diff
were read. Its current no-gate rule is unchanged. Both COMMON versions
are preserved. This new native was not retrieved or used in the proof;
no new-pair applicability or price is inferred from the coordination text.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Whole-packet self-audit

AUTHOR self-audit is not independent verification.

- The key optical tolerance is selected from the actual pF>0, proved
  from the full nonzero outgoing Z. The X angle is never used as a
  substitute for the separate L² FF4 estimate.
- The native34 profile, finite Fejer conversion and added nonaffinity
  mode spend three explicit ξ/3 slots. Every fixed derivative cost of
  the added mode is retained, and n also pays t≤a_nc.
- The odd central moment argument accounts for the moving centroid.
  Its centroid derivative term vanishes because m-1≥2 and B0 is
  rotationally symmetric. It excludes all centrally symmetric affine
  images, without requiring a new affine-orbit theorem.
- The complete outer inverse/observer formulas are on the fixed sphere
  and original exterior annuli. Actual moving q, normal and area are
  kept. The scalar identity P11 does not delete the surface Jacobian.
- Both full Gram and original linked load remain at the same six roots.
  The physical third coefficient may be nonzero. During drafting the
  source-box coefficient notation was corrected to c(β,A), whose
  third component need not vanish even in the limiting box.
- The exact source error is εsrc-εphys with P19's complete physical
  terms. No signed error is dropped, and old R5 Δ is not redefined.
- n is chosen only after every outer smallness/geometry/nonaffinity
  constant. h is chosen after the entire finite design. The full inner
  inverse and actual q charts declared after h never tighten e*.
- The five predicates are independent tests, not successful outputs.
  All are checked again with Va and q_+; q_D and the roots are unchanged
  because D itself is unchanged. No initial transfer estimate is
  differentiated to produce a moving response bound.
- The all-fixed-j claim uses finite recursions and the one fixed profile.
  It makes no all-order uniformity or cumulative summability assertion.
- The separate inner escape has its full inverse, q-chart and residual
  price. It is an available positive path, not a free executed correction.
- No deep-domain theorem for the old fixed ac6 profile is invoked.
  No raw augmented-range or conditional future inverse is needed.

Checks performed were mathematical hand review and documentary text,
native-string and hash checks. No numerical/symbolic mathematical
computation or verifier run occurred. Remaining mathematical risk is
the unverified whole argument, especially its generic-profile proof
adaptation and simultaneous source/chart intersection. Those are
explicit arguments in P, not assumptions hidden in the conclusion.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->
{
  "execution_backend": "PHAROS",
  "worker": "closurephase",
  "round": "R6",
  "status": "AUTHOR_RESEARCH_UNVERIFIED",
  "fact_id": null,
  "new_initial_design_only": true,
  "claimed_scope": [
    "one full real finite Fourier profile with paid nonaffinity mode",
    "one compatible finite even n and positive h at the complete six roots",
    "first full-X ordinary outer net decrease and complete finite costs",
    "first return to independent five-input class",
    "actual output positive normalized optical divisor"
  ],
  "not_claimed": [
    "old frozen optical divisor",
    "old-profile common deep domain for new profile",
    "strong augmented inverse or physical phase budget",
    "post-prefix scalar correction",
    "invariant iteration or summability",
    "exact equal-FF4 pair"
  ],
  "native_gate_called": false,
  "new_actor_or_goal_action": false,
  "mathematical_computation": false,
  "prior_physical_or_author_packets_changed": false,
  "access_exception": "Initial recall read the tail of this worker's own local_memory/notes.jsonl before enforcing the round-specific no-private-memory restriction. No further private-memory read or write occurred. This is recorded, not represented as zero private access."
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->
flowchart TD
  N34["native34: complete initial leading source and real profile"] --> Z["full Z, pF positive, one finite profile"]
  ED["native edce: complete outgoing uniqueness"] --> Z
  Z --> MODE["priced high mode and odd central moment"]
  N9["native9c: complete inverse and collar mechanism"] --> OUT["rebuilt new-profile outer geometry and response"]
  MODE --> OUT
  AFFC["native affc: full finite source and same-root transfer"] --> SEL["delta, finite even n, one positive h"]
  OUT --> SEL
  SEL --> H["actual first step and five-input first return"]
  H --> OPT["actual FF4 pairing and positive normalized divisor"]
  OUT --> OPT
  H --> ESC["paid separate complete-inner housing release"]
  AC6["native ac6: exact old profile; generic proof technique only"] -.-> OUT
  AC6 -.-> H

<!-- END DEPENDENCY_GRAPH.mmd -->


