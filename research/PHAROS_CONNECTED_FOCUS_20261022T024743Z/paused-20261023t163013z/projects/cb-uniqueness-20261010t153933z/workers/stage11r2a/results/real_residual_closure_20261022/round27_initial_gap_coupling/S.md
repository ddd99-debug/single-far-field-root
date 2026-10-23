# One initial small-gap real outer coupling and one physical decrease

execution_backend: PHAROS. Worker stage11r2a, round R27.
Status: COMPLETE AUTHOR CANDIDATE, not a verified fact.
No fact_submit is authorized or performed. All new lemmas are internal
to this one candidate. The previous R26 instance is unchanged.

## Physical objects and the unchanged observer

Fix k>0 and d in S² before any obstacle. The only physical incident
field is p(x)=exp(ik d·x), with coefficient one. A legal CB material
E is a nonempty bounded path-connected open subset of R³, with a
connected compact embedded one-sided smooth complete boundary and
connected own exterior G_E=R³\closure(E). Its actual total field
U_E=p+s_E solves (Δ+k²)U_E=0 in G_E, has zero complete wall trace,
and s_E is outgoing. The material normal points into its own exterior.
The complete complex FF4 convention is
s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Use the same fixed Cartesian frame (e1,e2,e3), e3=d, as the accepted
affc construction and master observer. Set R0=32/k, a0=8/k and

 B={(sqrt(x1²+x2²)-R0)²+x3²<a0²},  Σ=∂B,
 Y0(θ,φ)=((R0+a0 cosθ)cosφ,(R0+a0 cosθ)sinφ,a0 sinθ),
 J0(θ)=a0(R0+a0 cosθ).

Let ν be B's material normal, q_B=∂ν U_B its actual conormal,
and W its complete analytic inward continuation supplied by accepted
fact_id be009316fe50f7a8. Its initially available collar width is
denoted ε_available>0. No continuation of a subsequently moved B is
included in that input.

For a positive initial gap δ, write bδ=a0-δ and let Cδ be the same
solid torus with minor radius bδ, Γδ=∂Cδ,
Yδ(θ,φ)=Y0(θ,φ)-δν(Y0(θ,φ)),
Jδ(θ)=bδ(R0+bδ cosθ), and gδ(θ)=W(Yδ(θ,φ)).
Let Eδ be the complete outgoing Dirichlet solution operator on Cδ;
Pδ,y is its point Poisson column relative to PHYSICAL surface area:
Eδ u=∫Γδ Pδ,y u(y)dS_y. For δ=0, these denote B's operators.
Every observation of an outgoing field below includes its full FF4.

Keep precisely

 A={50/k<|x|<52/k}, A_plus={46/k<|x|<54/k},
 X=H²(A;C)⊕H²(S²;C), Y_plus=H²(A_plus;C)⊕H²(S²;C).

The second component is FF4. The volume H² norm counts every
Cartesian multiindex of order at most two once. The spherical norm
counts the function and its first two covariant derivatives with
the usual tensor norms. The inner product is conjugate-linear in
its first entry; (u,v)_R=Re〈u,v〉_X. No rotation average or change of
weights is made. T=diag(-1,-1,1) acts by pullback on both observations.

## The complete leading residual

The new initial choices below meet the two affc phase conditions

 Im(conj(gδ(θ_*))gδ'(θ_*))≠0,  gδ(θ_*+π)≠0.              (S1)

Here θ_* is one point fixed before n,h. Define
yδ=Yδ(θ_*+π,π), y=Y0(θ_*+π,π), and
fδ=(Re gδ,Im gδ,cosφ). Set
Hδ^0=(Eδ fδ,1,Eδ fδ,2,Eδ fδ,3), c0=(1,i,0)^T.
Superscript ∞ means the ordinary far field, equal to FF4/(4π).
Put Fδ^0=(Hδ^0)^∞, Gδ^0=(Fδ^0)*Fδ^0,
Eδ^0=||Fδ^0 c0||_L²(S²)²>0. For a column map H put
b(H)=4πH^∞(-d), G(H)=(H^∞)*H^∞, and
ρ(H)=-Im(c0* b(H))/(k||H^∞c0||²).
Let

 Dδ=Jδ(θ_*+π)Pδ,yδ fδ(θ_*+π,π)^T,
 rδ={-Im(c0* b(Dδ))
          -2k Re〈Fδ^0c0,Dδ^∞c0〉_L²}/(kEδ^0),
 Lδ=Dδc0+rδ Eδgδ.                                      (S2)

The symbol Dδ in (S2) is a three-column source map, not a material.
The scalar rδ is real. This is exactly the complete leading field
of fact_id affc6ad13adab66d, with its original load, every Gram
entry, all three columns, and passive normalization derivative.

## Candidate conclusion: initial coupling

There exist a prospective point θ_* chosen from B's actual q_B,
one smooth REAL T-odd profile f on Σ, and δ_c>0 such that:

1. As δ↓0, gδ/δ→-q_B in C¹ of the meridian. The same θ_*
   satisfies (S1) for all 0<δ<δ_c.
2. With moving physical source points, in the unchanged Y_plus,

   sup_y0∈Σ ||Pδ,Yδ(Y0^-1 y0)-P0,y0||_Y_plus=O(δ),      (S3)

   also after one tangential derivative in y0. The notation
   Yδ(Y0^-1 y0) is the globally defined parallel map y0→y0-δν(y0).
   Both volume H² and full complex FF4 H² are included.
3. The odd part of the COMPLETE Lδ is exactly

   Lδ^-=(Lδ-TLδ)/2
       =Jδ(θ_*+π)gδ(θ_*+π)(Pδ,yδ-Pδ,Tyδ)/2,
   δ^-1 Lδ^-→Z0
       =-J0(θ_*+π)q_B(y)(P0,y-P0,Ty)/2 ≠0.              (S4)

4. The profile f is a signed pair of fixed smooth lobes: choose
   β≥0 supported near y, ∫Σβ dS=1, with support disjoint from its
   half-turn, and set

   f(z)=-J0(θ_*+π)[β(z)-β(Tz)]/2.                       (S5)

   The lobe width, supports and every fixed C^j seminorm are chosen
   from B before δ,n,h. With V=E0(q_B f) and z0=||Z0||_X>0,
   the choices give ||V-Z0||_Y_plus≤z0/8 and

   (Lδ,V)_R=(Lδ^-,V)_R≥δ z0²/2>0.                     (S6)

The passive term cancels only in this pairing by exact parity.
It is not deleted from Lδ or from any physical residual.

Select ONE reduced initial collar width ε_B≤ε_available with
δ_*=min(ε_B/4,1/(2k))<δ_c. Freeze it before n,h. This is a new
initial member permitted by task §3.1, not an update of any earlier
physical seed. Adopt the already selected prospective point as
θ_*, and use only δ=δ_* thereafter. Write

 L=Lδ_*, ell=||L||_X, Wv=||V||_X,
 gpair=(L,V)_R>0, η=gpair/(ell Wv)∈(0,1],
 pj=gpair ||f||_Cj/Wv².                                (S7)

All these quantities are fixed before n,h; no lower bound uniform
as δ_*↓0 is claimed.

## Candidate conclusion: one fully physical consumer

There is one sufficiently large finite even n, s=2π/n, and one
strictly positive h_* such that the accepted affc construction,
made afresh with the above δ_*,θ_* and its complete original source,
gives an actual initial material D=D_(τ=0) contained in Cδ_*,
with closure(D)⊂closure(Cδ_*) and closure(D) compactly contained in B.
Its n² channels, original feedback row, route set, all three physical
coefficients, complementary field and six tuning roots are the ones
in that construction. Its physical initial residual is

 R=U_B-U_D=s²L+ε,  ||ε||_Y_plus≤s² ell η/4.             (S8)

Every existing affc source/geometry/root/chart/floor requirement is
retained for this newly chosen member. P and PARAMETER_LEDGER.json
give the simultaneous additional requirements; no old numerical
ledger, old value of h, or old delta is imported.

Put w=s²gpair f/Wv². In a fixed two-sided collar of Σ of width
ρ_out<δ_*/8, use a real cutoff χ equal to one near zero and set

 Φ_t(y+rν(y))=y+rν(y)+tχ(r)w(y)ν(y),   0≤t≤1,
 B_t=Φ_t(B),  R_t=U_Bt-U_D.                            (S9)

Extend Φ_t by the identity outside the collar. These are smooth
ambient diffeomorphisms supported inside |x|<44/k, fixing a
neighborhood of Cδ_*. Thus the inner material, all of its physical
walls, mouths, routes, roots, solution and conormal stay exactly
fixed during this OUTER step.

Each B_t is legal, with complete positive outer reach, and
dist(∂B_t,closure D)≥3δ_*/4. The complete outgoing weak operator
uses the unchanged sphere |x|=45/k and fixed original plane load.
It obeys a Neumann inverse budget and, in Y_plus,

 R_t=R-tE0(q_Bw)+N_t,
 ||N_t||_Y_plus≤C_B t²||w||_C6²
                   ≤t²s² ell η²/32.                   (S10)

Here C_B is a fixed outer constant chosen before n,h. Every fixed
C^j ambient, inverse, normal-graph, normal, physical-area and
regraph cost is finite, bounded by s² times the explicit recursive
constants in P. Those constants charge the δ_* collar cutoff and
all fixed profile seminorms. The actual new outer field and scalar
conormal satisfy the strong collar bounds in P, including

 q_Bt(Φ_t y)=|DΦ_t(y)^(-T)ν(y)| ∂ν(U_Bt∘Φ_t)(y),
 ||q_Bt∘Φ_t-q_B||_C1≤C_q s²p6.                         (S11)

The scalar factor in (S11) contains no surface-area Jacobian.
The physical area has the separate factor
det(DΦ_t)|DΦ_t^(-T)ν|. On the transported two lobes the actual
conormal retains a fixed nonzero lower bound. No new global
conormal-transversality or Gevrey condition is imposed.

With e=||R||_X, measured BEFORE this update and without any padding,

 ||R_t||_X²≤e²-(t/4)s^4 ell²η²,
 max_(0≤t≤1)||R_t||_X=e,
 ||R_1||_X≤q_step e,  q_step=sqrt(1-4η²/25)<1.           (S12)

The fraction depends only on this once-selected initial gap and
profile, and is independent of any later target precision. It need
not be 1/2. There is no comparison to the residual of the old R26
seed. The proof is existential and analytic; no numerical value for
δ_*, n, h_* or η is asserted.

## Exact scope

This is one coherent author candidate for a nonzero actual real
outer pairing and one physical fixed-fraction initial decrease.
All new arguments are supplied internally in P. Accepted
predecessors are affc6ad13adab66d, be009316fe50f7a8,
9c6765dbbdd8695f and edce6d1507222d53 at their stated scopes.
R25, R26 and helper advice are methods and direction, not facts.

This step gives no continuation of U_B1 through old G_Cδ_*,
finite escape from the housing obstruction, independent full-wall
H input-class return, uniform iteration, or exact distinct equal-FF4
CB pair. The inner housing remains fixed in this single step.
The longstanding housing/reentry obstacle remains open.
