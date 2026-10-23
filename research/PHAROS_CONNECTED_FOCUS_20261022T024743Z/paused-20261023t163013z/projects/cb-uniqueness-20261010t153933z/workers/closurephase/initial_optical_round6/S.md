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
