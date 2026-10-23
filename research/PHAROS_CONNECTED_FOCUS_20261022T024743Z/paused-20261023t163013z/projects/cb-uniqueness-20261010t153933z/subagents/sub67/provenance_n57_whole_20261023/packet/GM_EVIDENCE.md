# N57 complete finite correlated-to-ordinary handoff candidate

AUTHOR_UNVERIFIED. No native gate. Plan GM ab3150cdfefa7a4b.

<!-- BEGIN S.md -->
# N57 — finite correlated-source handoff to a complete ordinary receiver

execution_backend: PHAROS. AUTHOR_UNVERIFIED. One bounded N57.
No native gate, new actor, mathematical computation or automatic successor.
This is one complete candidate. Its source component is proved internally,
not assumed from the N56 author finding. All initial choices belong to one
new joint member; no previously qualified frozen instance is changed.

## A. Complete source construction and its internal finite conclusion

The following definitions and claims reproduce the finite source component.
The source proof sections P1--P8 are labeled SP1--SP8 in this packet;
their displayed equation numbers remain P1.1 etc. Part B strengthens
the INITIAL choices and proves the ordinary receiver. Assertions about
what this isolated source component does not establish are not limitations
of the complete handoff proved in HP1--HP8.

## Objects and the joint INITIAL selection

Fix k>0 and d in S², take an orthonormal frame with e3=d, and retain
only the coefficient-one plane p(x)=exp(ik d·x). A legal material is a
nonempty bounded path-connected open set with compact connected embedded
one-sided C∞ boundary and connected own exterior. U_E=p+s_E denotes its
actual sound-soft total field; the material normal points into its fluid.
For an outgoing field v, write
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2). Its ordinary far field is F_v/(4π).

The fixed observation norms are the squared-sum norms
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
Y_plus=H²({46/k<|x|<54/k};C)⊕H²(S²;C),
with the COMPLETE complex FF4 in the second component. The annular H²
norm sums all weak derivatives through order two, and the spherical H²
norm uses covariant derivatives through order two and area 4π. Source
columns use the induced C³ operator norm. The weak sphere is |x|=45/k.
All physical motions are supported inside |x|<44/k.

Let R0=32/k, a=8/k and
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}.
The original reference cavity is K0=B_(z1/k)(x0), x0=R0 e1, with z1
the first positive zero of spherical j1. Its three normalized real modes
are φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j, extended by zero. The same
three moments are ℓ_j(v)=∫K0 φ_jv. No other cavity or mode is introduced.

P1 constructs an independently chosen T_pre>0 and ε_*>0, before any
grid, channel scale or residual is selected, for the actual family
F_t=diag(1+t,1,1), B_t=F_t B, 0≤t≤T_pre. The actual U_Bt has a
single-valued Helmholtz continuation W_t through the ENTIRE wall into
the collar dist(x,∂B_t)<ε_*. A cutoff ambient map equals F_t near the
complete walls, is the identity near K0 and its future control collar,
and is the identity outside |x|<44/k. This is a nonrigid outer family.
W_t is obtained from the actual exterior solve, not by transporting W_0.

Choose ONCE, at this INITIAL stage,
0<δ≤min(ε_*/16,1/(4k)), b=a-δ,
C={(sqrt(x1²+x2²)-R0)²+x3²<b²}, C_t=F_t C, Γ_t=∂C_t.
The fixed-B continuation width in the initial affc construction may be
taken as 4δ, so its prescribed initial housing is exactly this C.
This is not a change to an already qualified positive-h design.

Write Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
Y_t=F_tY and J_t=|∂θY_t×∂φY_t|. P_t is the complete exterior
Dirichlet Poisson operator on C_t, with PHYSICAL AREA kernel P_t,y;
V_t=U_Ct. Put g_t=W_t|Γ_t. These are actual fields and satisfy
W_t=V_t+P_tg_t on all G_Ct=R³\closure(C_t).

Define the real profiles, in these fixed labels, by
f_t(Y_t(θ,φ))=(Re g_t(Y_t(θ,φ)), Im g_t(Y_t(θ,φ)), cosφ),
H_t^0=P_tf_t, c0=(1,i,0)^T, F_t^0=(H_t^0)^infinity,
G_t^0=(F_t^0)*F_t^0, b_t^0=4πF_t^0(-d), E_t=||F_t^0 c0||².
Here and below a star is the Hermitian adjoint, and infinity means
ordinary far field. The matrix notation F_t^0 is distinct from the
affine spatial map F_t.

Choose θ_* at t=0 satisfying the two affc conditions
Im(conjugate(g_0(θ_*))∂θg_0(θ_*))≠0 and g_0(θ_*+π)≠0.
Let y_*(t)=Y_t(θ_*,0), y_bar(t)=Y_t(θ_*+π,π), and
D_t=J_t(θ_*+π,π) P_t,y_bar(t) f_t(y_bar(t))^T.
For a column map D, put b(D)=4πD^infinity(-d). Define
r_t=[-Im(c0* b(D_t))-2k Re〈F_t^0 c0,D_t^infinity c0〉]/(kE_t),
L_t=D_t c0+r_t P_tg_t, and L0=||L_0||_X.

P2 proves L0>0 and selects a final T>0, independent of n,h,e, such
that 0<T≤min(T_pre,kδ/160) and throughout [0,T]
G_t^0≥g0 I, E_t≥E0/2, |g_t(y_bar(t))|≥|g_0(y_bar(0))|/2,
||L_t-L_0||_X≤L0/4, where g0>0 and E0=E_(t=0)>0.
No axisymmetry or vanishing third-column cross terms is asserted at t>0.
All finite source derivatives in t and the surface labels are bounded
on this fixed interval before n. Set L_plus=sup_t||L_t||_Y_plus.

## The finite curve and its actual source

Fix a smooth nondecreasing σ:R→[0,1], zero on (-∞,0], one on [1,∞),
with σ'>0 on (0,1). For 0≤λ≤1 prescribe
t(λ)=T σ(2λ), a_def(λ)=1-(15/16)σ(2λ-1).
Thus the first half moves both outer wall and complete housing while
a_def=1; the second half recovers at t=T with a_def decreasing to1/16.
This is ONE smooth compact path, not a two-parameter transfer assertion.

For one sufficiently large n divisible by4, put s=2π/n and use
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s, i,j=-n/2,...,n/2-1.
Let p0=(n/2-1,n/2-1), w=(n/2-2,n/2-1). The raw rows are
v_ij(t)=s²J_t(θ_i,φ_j)f_t(Y_t(θ_i,φ_j)).
P3 chooses constant real perturbations ε_ij, total norm at most s^8,
so r_ij(t)=v_ij(t)+ε_ij never vanishes and its normalized directions
are pairwise distinct and avoid both cavity poles on the WHOLE interval.
All ordinary rows have
nonzero third coordinate throughout; at t=0 their first coordinates
are also nonzero. The perturbation is chosen once, before h.

Remove p0. In its place use the initial affc horizontal feedback row
r_fb=(Re ζ0,Im ζ0,0) at y_*(t), where ζ0≠0 is the INITIAL complete
passive-feedback solution, |ζ0|≤C s^8. Keep this row fixed thereafter.
Multiply r_w(t) by 2-a_def(λ); all other ordinary rows have multiplier
one. Call the resulting exactly m=n² real rows a_p(λ) and their outer
endpoints y_p(λ). The multiplier is always positive. No moving
conormal-zero or exposed-chart conclusion is claimed from this choice.

Use ALL THREE columns in
H_λ=Σ_p P_t(λ),y_p(λ) a_p(λ)^T,
F_λ=H_λ^infinity, G_λ=F_λ*F_λ, b_λ=4πF_λ(-d),
ρ_λ=-Im(c0*b_λ)/(k||F_λc0||²), c_λ=ρ_λc0.
P4 proves G_λ≥g0 I/2, 3/4<ρ_λ<5/4. The real symmetric target A_λ
is the full interpolation formula (P4.4), with all six entries used.
It obeys (A_λ-ikG_λ)c_λ=b_λ; the third equation is retained even
though the target coefficient c_λ,3 is zero.

The first decision-bearing source conclusion is
R_src(λ):=U_Bt(λ)-[V_t(λ)+H_λc_λ]
          =a_def(λ)s²L_t(λ)+O_Y_plus(s³),                 (S1)
uniformly in λ, with constants fixed BEFORE n,h. The same expansion
holds after each prescribed finite number of λ derivatives, with
its own pre-n constant. It is a linked cancellation using the actual
W_t, original plane load, passive scalar and full Gram. Separate
order-one bounds for U_Bt and V_t are not substituted for (S1).

## Literal physical realization and finite recovery

P5 chooses one protected spherical cavity patch Q, disjoint from the
whole entry-direction tracks, and the original six quadratic controls
T_u on a fixed collar of Q. They remain fixed throughout the path.
All actual entry directions are ξ_p=a_p/|a_p|. P5 supplies disjoint
smooth routes from kx0+z1ξ_p to ky_p, with straight normal ends,
actual arclengths ℓ_p(λ), positive whole-path margins, and all finite
derivative bounds. K0 itself and its control collar do not undergo
the bulk affine motion. Literal circular distance tubes are rebuilt
around these routes; no affine image of a physical tube is used.

Let (λ_j,ψ_j) be all real orthonormal Dirichlet eigenpairs of the unit
disk, with μ²=λ_1 and ψ_1 positive. Let D0 be its spectral square root
and Λ_half the positive half-space DtN of the zero-extended disk trace.
Their common energy space is the completion of compactly supported
smooth disk traces for the norm squared
Σ_j sqrt(λ_j)|〈f,ψ_j〉|²+∫R²|ξ||Fourier(E_zero f)(ξ)|²dξ,
where E_zero is zero extension and Fourier has unitary factor(2π)^-1.
Put A_cell=〈(D0+Λ_half)^-1 1,ψ_1〉, q0=Nk j1'(z1)<0 and
γ_cell=-2μA_cell²q0/k³>0, the constants of accepted428. Set
β_p(λ)=μ^-1 log(|a_p(λ)|/[γ_cell sqrt(3/(4π))ℓ_p(λ)^3]),
r_p(h,λ)=ℓ_p(λ)h[1+hβ_p(λ)], θ_h=h³exp(-μ/h).
Here r_p and ℓ_p are dimensionless; physical radii are r_p/k.
Use the same fixed be009 smoothed minimum at width h²/100, with
the fixed cavity defining function, a defining function for C_t,
and exact tube functions (dist(z,route_p)²-r_p²)/(2r_p).
Apply only the original six-control map T_u to this material.

P6 checks every input I1–I6 of accepted 428d11a65fe08077. For I6 the
fixed auxiliary enclosing body is the original B: C_t⊂⊂B with gap
at least3δ/4. This does not identify B with the moving physical B_t;
the latter has the separately proved gap dist(C_t,∂B_t)≥δ.
Accepted428 is applied only to the one supplied smooth λ path.

After the continuum source constants are fixed, choose n so the
remainder in (S1) is ≤s²L0/512, and then fix its real rows and all
finite route/control/defining-function data. Choose ONE
joint INITIAL h_*>0 satisfying the complete affc initial thresholds,
the complete428 thresholds, and E_plus(h_*)≤s²L0/512. No parameter
is reselected after the initial physical pair is qualified for this
finite proposition. At the unique small real roots
Re Z(h_*,λ,u_h(λ))=θ_h*² A_λ,
let D_λ be the resulting actual material. All three moments, full
complementary background, original load and physical coefficients
are those of accepted428 at those SAME roots.

The initial D_0 is literally an affc τ=0 design: all rows, endpoints,
routes, arclengths, defining functions/extensions, smoothing, six
controls, modes/moments, target A_0, h_* and unique root agree.
No initial retuning or preprocessing is left outside the comparison.

Writing R_λ=U_Bt(λ)-U_Dλ and e0=||R_0||_X, the candidate proves
e0>0, ||R_1||_X≤(7/85)e0,
sup_(0≤λ≤1)||R_λ||_X≤(107/85)e0,
inf_(0≤λ≤1)||R_λ||_X≥(11/257)e0.                       (S2)
Also sup_λ||R_λ||_Y_plus≤[(256L_plus/L0+1)/255]e0.
The full physical source-transfer error is an absolute tolerance fixed
before h; no derivative is inferred from its C0 convergence.

All D_λ,B_t are legal and different, the actual nesting gap is≥δ,
the channel radius is≥ℓ_min h_*/(2k), complete reach is≥c_geo h_*²/k,
and genus(∂D_λ)=m. COST_LEDGER.md gives every finite full-wall,
normal, area, tuning, field, inverse, ambient and regraph cost. These
costs may depend strongly on this finite n,h_*; affordability for a
future controller is not a conclusion.


## B. The ordinary receiver, specified before qualification

The source construction in part A is an INTERNAL component of this
candidate, with its complete proof and costs reproduced in P.md.
The N56 author finding is not a predecessor. We make stricter INITIAL
choices in that same construction; no formula defining its physical
output is replaced. The source endpoint below is always D_1 at its
same six roots, its same n and positive h, together with the actual
affine target B_T. Write B_0=B, Sigma=partial B, ell=||L_0||_X=L0,
and L=Obs L_0. Obs records the fixed annular field and complete FF4.
The notation b_o below is an outer normal height, not the housing
minor radius b=a-delta in part A.

Use the actual initial-field mechanism in accepted
fact_id ac6edaca56e3ddfa, S3--S6, before choosing the grid:
choose theta_* prospectively from q_B0, and choose one nonzero real
trigonometric polynomial f on Sigma, odd under
J=diag(-1,-1,1), with response
V_0=Obs E_B0(q_B0 f). Here E_E is the complete outgoing exterior
Dirichlet solver for a legal material E, and q_E=partial_nu U_E.
Choose delta sufficiently small to satisfy part A and

 (L,V_0)_R=eta ell v_0>0, v_0=||V_0||_X, 0<eta<=1.       (H1)

The real inner product is the real part of the complex inner product,
conjugate-linear in its first argument. This invokes the accepted
small-gap profile construction, not its already selected physical
instance or its phase-chart input class.

Fix the complete outer normal chart

 Phi^B[b_o](y+r nu_0(y))
       =y+r nu_0(y)+chi_B(r)b_o(y)nu_0(y),               (H2)

identity off a fixed collar, with chi_B=1 near r=0. This collar,
inside radius 41/k, is not shrunk to avoid D. The inner map is a
separate map. Write B[b_o]=Phi^B[b_o](B_0),
nu[b_o](Phi^B[b_o]y)=D Phi^B[b_o]^{-T}nu_0/
                         |D Phi^B[b_o]^{-T}nu_0|,
f[b_o](Phi^B[b_o]y)=f(y) nu_0(y).nu[b_o](Phi^B[b_o]y), and

 V[b_o]=Obs E_B[b_o](q_B[b_o] f[b_o]).

Accepted ac6, its complete forward assertions S7--S9, supplies a
radius r_B>0, complete inverse bound K_B, outer reach r_out>0,
strong collar/conormal bounds H_B,Q_B, and actual response prices
M,L_resp,C_mix<infinity on ||b_o||_C6<=r_B. Enlarge the
inverse and strong-field/conormal caps by a factor two for
strict slack at the states used below. The response bounds are

 ||R(D,B[b_o+af])-R(D,B[b_o])+a V[b_o]||_Yplus<=M a^2,
 ||V[b_o+af]-V[b_o]||_Yplus<=L_resp |a|,
 ||V[b_o]-V[c_o]||_Yplus<=C_mix ||b_o-c_o||_C6.          (H3)

Here R(D,B)=Obs(U_B-U_D); D is unchanged during this segment.
Take M,L_resp>=1 and shrink r_B as in that accepted result so
3v_0/4<=||V[b_o]||_X<=5v_0/4. These are complete forward estimates
on an independent outer height ball; their proof does not use an
inner q-zero. All norms/areas/conormals are actual ones.
The outer constants are fixed before n,h and independent of D.

Put F_j^+=max(1,||f||_Cj), v_-=v_0/2, v_+=2v_0,
tau=1/4, mu=eta/8, C_*=max(1,M,L_resp), and

 e_*=min{1, v_-^2/(64 tau C_*),
              r_B v_-/(64 F_6^+), delta v_-/(64 F_0^+)}. (H4)

P proves that the actual affine B_t has a unique normal height
b_A(t) in (H2), with b_A(0)=0, smooth dependence and
||b_A(t)||_Cj<=A_j t for every fixed j. Before n or h, shrink T ONCE,
retaining T>0 and all source conditions, so on 0<=t<=T

 ||b_A(t)||_C6<=r_B/32,
 ||L_t-L_0||_X<=eta ell/64,
 ||V[b_A(t)]-V_0||_Yplus<=eta v_0/64.                  (H5)

This is actual eta-dependent variation, not merely ell/4.
Select the same finite-source path t(lambda),a_def(lambda) as in
part A, with a_def(1)=1/16. Its source error constant C_R is fixed
before n. In the one joint initial selection impose additionally

 C_R s<=ell eta/2048,    S0:=s^2 ell<=e_*/8,
 E_plus(h_*)<=S0 eta/2048.                             (H6)

All original source, route, root, affc and accepted428 conditions
remain. The total physical/source error is now <=S0 eta/1024.
Mark a point on the top circle x3=a-delta of the housing, away
from every mouth label, and make its compact patch exposed by one
additional INITIAL small-h condition. P shows this is possible.

Here is an independent ordinary receiver, not ac6's class with a
deleted assumption. The following constants are determined from
the full SOURCE DATA and h_* before any qualification claim.
Let D_ref=D_0, and let Xi_lambda be the complete source ambient
maps from D_ref. Let B_j(h_*)>=1 be their explicit full C^j map,
inverse and path-cost upper bounds from the reproduced source
ledger. They are bounds furnished by its recurrences, not maxima
of unknown successful residuals. Let C_data be the source
complement/lift constant in accepted428's complete block-inverse
estimate, instantiated in SP6, and c_geo its positive reach
constant for this supplied family. Let

 r_s=c_geo h_*^2/k,
 M_full=C_data[1+2/(k g_* theta_h*^2)], g_*=g0/2,
 K_s=B_1^6 M_full, G_6=4 B_6, K_I=4 K_s.              (H7)

Increase B_1 if necessary to bound both composition operators on
H1 by B_1^3. This is a geometric norm conversion, included in B_j.
Take finitely many marked compact channel core arcs in the fluid
of D_ref, extended a little into their endpoint fluid regions.
Let c_ref>0 be their distance from the complete material boundary.
Set c_s=c_ref/B_1; the source transport preserves clearance >=c_s.
The actual source tubes also have their stronger literal radius
bound ell_min h_*/(2k).

Fix nested complete fluid collars of partial D_ref. Uniform local
Dirichlet estimates with C6 map/inverse cap G_6 and full inverse
cap K_I give constants H_I,Q_I: twice the resulting H4 bound of
the pulled total field and twice the C1 bound of the pulled actual
conormal. P gives the coefficient/normal formulas defining these
finite bounds. No conormal zero, nonzero lower bound, divisibility
or phase chart is requested or used.

The geometric envelope G consists of independent smooth ambient
diffeomorphisms (Psi_D,Psi_B), identity outside |x|<44/k, applied
to (D_ref,B_0), with strictly nested legal images and positive
complete reach and marked channel clearance. Every fixed derivative
and inverse derivative is finite. It imposes no source equation,
retained housing patch, or relation between the two ambient maps.

The eligible class C_ord consists of marked pairs (D,B[b_o]) in G
passing ALL the following tests with the same constants:

1. ||b_o||_C6<r_B/4. The full outer inverse is <=K_B, and its
   pulled H4 total-field and C1 actual-conormal bounds are <=H_B,Q_B.
   Higher fixed smooth seminorms are finite and recorded.
2. D=Psi_D(D_ref), with the sum of the C6 displacement/inverse
   displacement norms <G_6, full pulled weak inverse <K_I, reach
   >r_s/2, and clearance of every marked fluid core >c_s/2.
   Its pulled H4 total-field and C1 actual-conormal norms are
   <H_I,Q_I. All higher fixed seminorms are finite. The complete
   inverse contains the cavity, every channel, all rounded mouths,
   and every hidden fluid region.
3. gap:=dist(partial B[b_o],closure D)>3delta/4.
   All geometry is inside radius 44/k; both own exteriors and
   both materials and complete boundaries have the legal
   connectedness properties. In particular the materials differ.
4. For the ACTUAL R and V[b_o],
   0<e=||R||_X<e_*, v_-<||V[b_o]||_X<v_+, and
   theta=(R,V[b_o])_R/(e||V[b_o]||_X)>mu.
5. The next-use reserves are
   ||b_o||_C6+2e F_6^+/v_-<r_B/2,
   gap-2e F_0^+/v_->delta/2,
   M tau e/v_-^2<1/16, L_resp tau e/v_-^2<1/16.

This class is defined by fields and geometry on an open set of
complete ordinary controls. Its defining tests refer to neither
a successful future update nor membership in the source curve.
The constants may be large and depend on the one initial n,h_*.
Only the outer price and e_* must, and do, precede those choices.

The ordinary control directions are real smooth normal velocities
on both COMPLETE walls. At a state of this class their actual
linearization is
DR[f_D,f_B]=Obs E_D(q_D f_D)-Obs E_B(q_B f_B).
Local availability and prices for these directions are proved in HP7;
this declaration is not an inverse or target-surjectivity assumption.

The deterministic ordinary rule, defined for every input in C_ord, is

 a_R=tau (R,V[b_o])_R/||V[b_o]||_X^2>0,
 D(u)=D, B(u)=B[b_o+u a_R f], 0<=u<=1.                (H8)

Every such call uses the new U_B, q_B, normal, area and V at its
current input. Source equations are not invoked by the receiver.
Its complete pair inverse is bounded by max(K_I,K_B); its inner
operator perturbation along (H8) is exactly zero.

The finite handoff program is fixed in advance: execute the
source formula for 0<=lambda<=1, evaluate the five C_ord tests
at its literal endpoint, and, when they hold, execute (H8).
If they fail, the rule reports failed qualification; it does
not select a new h or seed. The theorem below proves that these
predeclared tests all hold for the jointly selected member.
There is no union class defined from successful outputs.

## C. Finite handoff theorem (the conclusion of this candidate)

There is one joint initial choice of delta,T>0, finite n and
positive h_* meeting all of A--B, such that the literal source path
of A and the ordinary rule (H8) have the following properties.

(i) With e_0=||R(D_0,B_0)||_X before any motion, the source curve
has the original bounds
max e_lambda<=107e_0/85, e_1<=7e_0/85,
min e_lambda>=11e_0/257>0, with all complete finite costs.
Its actual endpoint is (D_1,B_T)=(D_1,B[b_A(T)]).
There is no change of source rows, roots or fields at the handoff.

(ii) In fact every state of this source curve passes the independent
C_ord tests with strict inner and reserve margins, and its actual
response angle is >=7eta/8. In particular the endpoint is a
qualified recipient input at the SAME n,h_*. This stronger
assertion is not the definition of C_ord.

(iii) For any input in C_ord, (H8) has finite full costs, nonzero
output residual, and

 ||R(u)||_X^2<=e^2-u tau theta^2 e^2,
 max_u||R(u)||_X=e, ||R(1)||_X<=q e,
 q=sqrt(1-eta^2/256)<1.                               (H9)

For the actual recipient input (D_1,B_T), its first actual output
(D_1,B[b_A(T)+a_R f]) passes the identical C_ord tests. Its new
angle is >=35eta/68>eta/2>mu. Thus every next-use hypothesis of
this receiver is paid, including its actual forward problem.
The combined source-plus-receiver path obeys

 max e<=107e_0/85,    e_final<=q (7/85)e_0.             (H10)

Its complete finite geometry/field/normal/area/regraph costs are
the source ledger plus the explicit ordinary costs in P, with all
coordinate compositions included. Its gap is >15delta/16 on
the receiver segment and >=delta on the source segment. Channel
and reach lower bounds stay positive at this fixed h_*.

(iv) The full-wall freedoms in C_ord are operational. From either
the actual receiving state or its first output, every prescribed
smooth real complete inner or outer ordinary velocity admits a
positive interval in C_ord, with explicit local forward, inverse,
normal, area, map and regraph costs. In particular a paid positive
outward normal motion of the ENTIRE inner wall lies in C_ord and
puts material above x3=a-delta. It therefore leaves every housing
C_t, 0<=t<=T, of this source implementation. The size of this
additional available inner motion may depend on h_*; the original
affine travel T does not. It is not included in (H10) unless it is
executed and its separately stated budget is added.

The receiver's first outer output is not any affine B_t: those
heights are J-even and its nonzero odd part is a_R f. It retains
no open piece of B_T. This is an actual qualified state beyond
the source representation, with an additional paid inner release.

This is one finite correlated-to-ordinary handoff with first
ordinary reuse. It is not a universal return theorem for C_ord,
renewal of the evolving residual, nonstalling iteration, summable
infinite geometry, or an exact equal-FF4 pair. It does not assert
the N56 output's q_D zero charts or membership in ac6's different
phase-chart class. The whole new result is AUTHOR_UNVERIFIED.
No native fact_submit is authorized or performed in this round.

<!-- END S.md -->

<!-- BEGIN P.md -->
# N57 complete proof attempt

AUTHOR_UNVERIFIED. All new source and handoff arguments are internal.
Only the five named accepted native facts are correctness inputs.
The source text is reproduced in full, including its complete cost ledger.
Its old local P1--P8 references mean SP1--SP8 below. Its standalone
scope limitations distinguish that component from the handoff proved later.

# N56 — complete argument for the bounded finite component

AUTHOR_UNVERIFIED. All new steps are internal to this one candidate.
Accepted inputs are affc6ad13adab66d (initial source/controller),
be009316fe50f7a8 (fixed torus, cavity, controls and source conventions),
9c6765dbbdd8695f (actual fixed-space exterior formulation), and
428d11a65fe08077 (conditional C0 transfer for one supplied smooth path).
The external analytic estimate is specified in P1. Advice and N54/N55
are method leads only. The target here is S.md, not the exact-pair goal.

## SP1. An actual moving outer solve and a common complete collar

First declare the affine direction M=e1 e1^T. In physical coordinates
choose a fixed smooth cutoff χ which is zero for
k|x-x0|≤z1+1, one for k|x-x0|≥z1+2 and k|x|≤41,
and zero for k|x|≥43. It can be a product of the two indicated radial
cutoffs. Both norms are evaluated away from their nonsmooth origins
in the transition regions, and the cutoffs are constant near those
origins. Define Ψ_t(x)=x+tχ(x)x1e1. Choose a preliminary positive
interval small enough that |t| ||D(χx1e1)||∞≤1/4 and |t|≤1/160.
The inverse equation x=y-tχ(x)x1e1 is a contraction, so Ψ_t is a
global smooth diffeomorphism for real t in this interval. It agrees
with F_t near ∂B, fixes K0 with a collar, and is identity outside43/k.
The image of B is B_t: its boundary is F_t∂B and its bounded material
side is the image side. Thus every B_t is a legal solid torus. Its
boundary is analytic although the remote cutoff is only smooth.

For the actual exterior equation truncate at45/k. On the fixed zero-
trace space of B set
  B_t(u,v)=∫(A_t∇u·∇conjugate(v)-k²J_tu conjugate(v))
              -〈Λ_45 Tr u,Tr v〉,
  A_t=det(DΨ_t)(DΨ_t)^-1(DΨ_t)^-T, J_t=det(DΨ_t),
  ℓ_p(v)=〈∂r p-Λ_45p,Tr v〉.                            (P1.1)
The complete outgoing spherical DtN and the original load are
unchanged. The reference inverse has finite norm N by the actual
solver in fact9c, proof II.1, also constructed in be009. For complex
t the displayed coefficients are defined algebraically, without
complex conjugating t. They are holomorphic for small |t|. Direct
matrix bounds give ||B_t-B_0||≤C_op|t| in H¹→(H¹)*, with finite
C_op depending on the fixed cutoff,k. Require C_op|t|≤1/(4N).
The Neumann series then gives an inverse of norm≤2N and
  u_t=B_t^-1ℓ_p, sup||u_t||H¹≤2N||ℓ_p||.               (P1.2)
For real t, change of variables and outgoing uniqueness identify
u_t=U_Bt∘Ψ_t. This step solves the new physical problem; it does not
assert that U_B∘Ψ_t^-1 solves it. No material eigenfrequency is
excluded and no large-frequency inverse estimate is imported.

Here is the precise external input. Costabel–Dauge–Nicaise,
Corner Singularities and Analytic Regularity for Linear Elliptic
Systems, Part I: Smooth domains, author preliminary version February
2010, Theorem2.7.1(i), estimate(2.68), gives factorial local Sobolev
bounds for H² solutions of analytic second-order elliptic systems on
an analytic boundary piece with admissible complementing analytic
boundary operators. With zero equation and Dirichlet data the bound
is |u|H^m(Ω1)≤m! A^(m+1)||u||H¹(Ω2), m≥2, on nested charts.
Remark2.6.8 makes the constants depend continuously on chart radius,
the basic H² constant, the inverse highest-normal coefficient and
coefficient analyticity moduli. Proposition2.6.4 includes the normal
derivatives. Primary source:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf .
The relevant proof passages were read; no arXiv identifier is supplied
for this preliminary text. The theorem-search results were irrelevant,
not a replacement source. Dölz–Henríquez2305.19853v2 is not an input.

We now verify its application uniformly, rather than postulating a
family of continuations. Cover the outer torus by finitely many
angular rectangles strictly shorter thanπ in each coordinate, with
nested rectangles, using the analytic coordinates
 ((R0+(a+r)cosθ)cosφ,(R0+(a+r)cosθ)sinφ,(a+r)sinθ).
Take |r|<1/k and smaller angular rectangles for the actual estimates.
The radial and azimuthal metric factors are bounded away from zero:
a+r≥7/k and R0+(a+r)cosθ≥23/k. These charts and their local inverses
have common positive complex radii and factorial derivative bounds.
This follows directly from the sine/cosine functions and the local
square-root/arctangent inverse branches on these separated compact
rectangles; finitely many shrinkings give one radius. Near the entire
wall DΨ_t=I+tM, spatially constant. After flattening the pulled-back
equation its coefficients therefore have common bounds
  ||∂^α a_t||∞≤M_a L_a^|α| |α|!,                       (P1.3)
uniform for small complex |t|. Their principal part is a small
perturbation of the fixed strongly elliptic principal part.

In the paper's Definition2.2.20 the scalar Dirichlet choice has
N=1, N1=0, N0=1 and the identity Dirichlet projector/operator;
the two-real-component version has N0=N=2 and identity projector.
Definition2.2.31 asks for invertible interior principal symbol and
an isomorphism from decaying tangent modes to boundary values.
For zero Dirichlet data the complementing condition at t=0 follows
by solving the decaying principal half-space mode: its boundary
amplitude must be zero. For the small complex perturbation the
basic H² estimate persists by absorption. Specifically, apply the
fixed local H² estimate to w and write L_0w=L_tw+(L_0-L_t)w;
choose |t| so C_H²||L_0-L_t||H²→L²≤1/2 in each of the finitely
many charts. First-order differences are controlled in the same
norm. The Dirichlet operator is unchanged. The resulting constant
is at most2C_H². Ellipticity and the inverse highest-normal
coefficient are uniformly controlled by the same small perturbation.
For complex coefficients this is the corresponding two-real-component
system; the same absorption estimate and noncharacteristic normal
coefficient apply. These checks supply all the stated dependencies
of the analytic estimate; remote cutoff derivatives are not being
called spatially analytic. Smooth up-to-boundary regularity needed
to start the H² estimate follows from the fixed weak inverse and
the local Dirichlet elliptic estimates, as in fact9c II.1–II.2.

The factorial estimate and Sobolev embedding on a smaller half-chart
now give fixed M_*,L_* with
  sup|∂^αu_t|≤M_* L_*^|α| |α|!                         (P1.4)
for all α, uniformly in the preliminary disk of complex t. Indeed
apply the Sobolev estimate at order |α|+2 in dimension3; the factor
(|α|+2)!/|α|! is absorbed by increasing L_*. Coordinate changes
preserve this form of the bound. All normal derivatives are included.

For completeness the continued traces used later are smooth in the
parameter, not just separately existing. The Neumann series makes
u_t holomorphic with values in H¹. Its Cauchy coefficients can also
be integrated in every fixed H^r on smaller charts, using the uniform
H^r bounds just proved. The integrals agree with the H¹ coefficients
by inclusion, and their H^r norms are bounded by M_r times the inverse
radius to the coefficient order. Their series therefore converges in
every smaller H^r parameter disk. Apply the same argument with (P1.4)
to the boundary Taylor coefficients. The resulting normal Taylor
series and all fixed parameter derivatives converge uniformly after
one further spatial and parameter shrink. This proves smooth (in
fact locally analytic) parameter dependence of the spatial extension.
This argument uses the actual pulled-back equation; it does not infer
spatial continuation from parameter holomorphy alone.

Taylor's series at a boundary point converges for a fixed radius
below a geometric multiple of1/L_*. Taylor's remainder on the
exterior side tends to zero by (P1.4), so this series agrees there
with u_t, and its analytic equation holds on both sides. Choose a
finite tubular cover with nested tangential bases. Neighboring
extensions agree: for a point in their sufficiently small tubular
overlap, the normal segment through its boundary footpoint has an
overlapping neighborhood reaching the exterior, where both equal
the actual solution; analytic uniqueness continues equality down
that segment. Shrinking below the common tubular radius rules out
overlaps of different sheets. The finite cover thus glues to a
single-valued extension on the complete small collar. Pushing by
F_t near the wall gives W_t with one physical width ε_*>0 for
0≤t≤T_pre. These constants were chosen before δ,n,h or e.

Now choose δ as in S. The whole layer is
  B_t\closure(C_t)=F_t(B\closure(C)).
For x in B\closure(C), the original inward normal segment from ∂B
has length at mostδ; its image has length at most(1+T_pre)δ≤2δ.
Thus every point of the layer and its inner boundary has distance
at most2δ≤ε_*/8 from ∂B_t. There is a positive remaining collar
margin≥7ε_*/8, not merely a collection of continued mouth points.
Also dist(closure C_t,∂B_t)≥δ, since the least singular value of
F_t for t≥0 is1. W_t is consequently defined on all G_Ct and in a
neighborhood across Γ_t. All finite trace/parameter bounds there
are fixed before n. The cavity clearance is uniformly positive:
at t=0 it is at least b-z1/k>3/k, and small t loses at most40t/k.
The previously chosen cutoff is one near Γ_t and zero in a fixed
neighborhood of the original cavity and controls.

The difference W_t-V_t is outgoing on G_Ct and has trace g_t.
Outgoing Dirichlet uniqueness yields
  W_t=V_t+P_tg_t on ALL G_Ct.                            (P1.5)
This is the actual moving-target cancellation required by the task.

## SP2. Full rank, original load, and a pre-grid nonzero defect

The sealed housing C_t is a smooth analytic compact family. The same
fixed-space weak construction on C, with a possibly smaller parameter
interval, gives its complete outgoing inverse and every fixed smooth
parameter derivative. Higher derivatives follow by differentiating
the analytic inverse in H¹ and applying the local elliptic estimates
at the required finite spatial order. The observation annulus starts
at46/k while the housings lie inside41/k. The exact Green construction
  P_t,y(x)=∂ν_y Φ_k(x-y)-Λ_Ct[Φ_k(x-·)|Γ_t](y)
and its full far-field counterpart give uniform finite derivatives
in x,ω,y,t on these separated sets, by this inverse and boundary
regularity. Thus their H² annulus/full-FF4 bounds and all finite
source derivatives are uniform. The physical normal and area are
  ν_t(F_ty)=F_t^-Tν_0(y)/|F_t^-Tν_0(y)|,
  dS_t(F_ty)=det(F_t)|F_t^-Tν_0(y)| dS_0(y).            (P2.1)
These factors are retained in J_t and P_t,y. In particular no fixed
reference-area kernel is silently used. For the actual outer field
q_Bt∘Ψ_t=|DΨ_t^-Tν_B|∂ν_Bu_t, since u_t vanishes on ∂B.
It is the new U_Bt, not U_D, that occurs in this identity.

At t=0, be009 gives independence of Re g_0, Im g_0 and cosφ, and
strict positivity of G_0^0. One way to see why the third profile is
valid at this starting point is that its azimuthal modes are±1,
whereas the first two have mode0. That argument is not repeated at
t>0. Instead H_t^0 and its far fields are continuous in their full
observation norms by P1 and the actual Poisson construction. Hence
||G_t^0-G_0^0|| can be made less than half the smallest eigenvalue
of G_0^0 by fixing a positive parameter interval before n. This
proves rank on the ENTIRE selected nonaxisymmetric family. It also
gives a common positive E_t. All cross terms, including G_13,G_23,
are retained. Real symmetry of G follows by applying the exterior
bilinear reciprocity and conjugated Green identities to the three
real boundary profiles. This is the calculation in be009 P2, which
uses no symmetry of the housing. The same argument by smooth real
approximation applies to the later finite real boundary measures;
the full far fields of the approximants converge by the smooth
source kernels, so real symmetry passes to the point-source Gram.

The plane/outgoing Green identity gives for every real profile f
  4π(P_tf)^infinity(-d)=∫Γ_t f q_Ct dS_t.
The imaginary energy of W_t in the COMPLETE layer B_t\closure C_t
is zero: the outer trace is zero and the differential operator is
real. Insert (P1.5) at the inner boundary and use its outward-to-fluid
normal to obtain
  Im(c0*b_t^0)+kE_t=0.                                  (P2.2)
This is the original-load passive compatibility. It is valid on the
new nonaxisymmetric geometry without prescribing a complex source
coefficient or deleting any radiation mode.

The native affc statement/proof P1 supplies θ_* with both required
conditions. Its P4 supplies precisely the t=0 field L_0 of S and
proves ||L_0||_X>0, using the nonzero point-source coefficient at the
far limiting node. These are accepted inputs at the newly chosen
initial δ, not claims imported from N54. The formulas defining
D_t,r_t,L_t are continuous in Y_plus and smooth to every fixed
parameter order by the preceding estimates and E_t>0. Therefore
there is a positive final T≤T_pre on which all inequalities of S
hold. Also impose T≤kδ/160 and any previous cutoff/inverse bounds.
For a fully specified existential selection, take the first member
T_pre/2^j of the dyadic sequence for which the stated SUPREMUM
inequalities hold on [0,T] (and on a slightly larger interval where
smooth extension is needed). Continuity and the strict t=0 margins
prove this set is nonempty. This is a declaration in terms of the
actual continuum fields before n; it is not a computable numerical
certificate or an adjustment after a residual has been observed.

The condition T≤kδ/160 also gives
  sup_(x∈C,t∈[0,T])|F_tx-x|≤40T/k≤δ/4,
  dist(closure C_t,∂B)≥3δ/4.                             (P2.3)
The fixed auxiliary nesting body needed for428 is thus the original
B. All physical B_t and C_t are within41/k, leaving a margin3/k to
the support boundary. The outer motion is nonrigid: at t>0 the
e1 extent of B_t increases while its e2 extent does not. No positive
time is selected as a function of e,n or h.

## SP3. One finite signed-grid family with whole-interval entry avoidance

For the three columns let
T_j(t,θ,φ)=J_t(θ,φ) f_t,j(Y_t(θ,φ))
             (P_t,Y_t(θ,φ),4πP_t,Y_t(θ,φ)^infinity).
These are periodic Y_plus-valued C^r functions, uniformly for every
fixed r, with the same property after every fixed number of t
derivatives. Integrating their Fourier coefficients by parts using
(1-∂θ²-∂φ²)^2 gives
  ||T_hat_j(t,l)||≤C(1+|l|²)^-2.
The right side is summable in dimension2. Absolute convergence and
the periodic node rule show that only frequencies l=nq survive
besides the constant term, and therefore
  ||H_raw,t-H_t^0||≤C_Q s^4.                            (P3.1)
The same bound holds for each fixed number of parameter derivatives.
This is actual periodic quadrature cancellation, not a sum of local
absolute second-order errors. All constants here are fixed before n.

Choose n divisible by4. Then none of cosφ_j is zero, and its smallest
absolute value is sin(π/n). Since J_t has a positive common lower
bound, every raw third row coordinate has magnitude≥c_n>0 for all
t, where c_n is of order s³. Restrict the constant perturbations
ε_p to an open ball in R^(3m) small enough that Σ|ε_p|<s^8 and
|ε_p,3|<c_n/2. This ensures nonzero rows and nonzero third coordinates
throughout the interval. We next choose a tuple in this same ball
avoiding every positive parallelism and every zero first coordinate
at t=0; doing so costs no larger source error.

Here is a direct proof that such a constant tuple exists. For a pair
p≠q, positive parallelism means
  ε_p=α(v_q(t)+ε_q)-v_p(t), α>0.                         (P3.2)
All row norms are bounded above and below on the chosen perturbation
ball and parameter interval. Thus the α needed for a collision lie
in some fixed compact interval [c_n',C_n']; a countable covering by
such intervals would also suffice. Treat t,α and all ε except ε_p
as parameters. The right-hand prescription is a smooth map from a
space of dimension3m-1 into R^(3m). On compact boxes it is Lipschitz.
Covering its parameter box by cubes of sideη shows its image has
3m-dimensional outer volume at mostCη: there are O(η^-(3m-1)) cubes
and each image fits in a ball of volumeO(η^(3m)). The bad set thus
has measure zero. Avoiding either cavity pole is handled in the
same way: a pole direction imposes ε_p,1=-v_p,1(t) and
ε_p,2=-v_p,2(t), leaving one free row coordinate and t, again
dimension3m-1 after the other rows are included. Take the finite
union of these bad sets, pair collisions, and the finite hyperplanes
for zero first coordinates at t=0. Their union
cannot fill the open perturbation ball. This proves a simultaneous
choice. The bad set is closed on each compact parameter range, so
one may specify a choice as the first rational tuple in an enumeration
lying in the open good subset. This is an existential rule, not a
claimed finite computation of all-time avoidance.

Remove p0 and use the native INITIAL affc feedback construction with
these t=0 rows, this θ_* and e_src=s³/k. The hypotheses are the same
total perturbation bound, nonzero first/third coordinates and distinct
entry directions required there; no particular perturbation algorithm
is used downstream in its proof. It supplies ζ0≠0 and |ζ0|≤C s^8,
including its original passive feedback and load. We freeze ζ0 for
this finite moving experiment. Every ordinary row remains off the
horizontal plane, so none can have the direction of this feedback
row. Multiplying the w row by2-a_def preserves directions. The
nonzero row norms and pairwise entry distances therefore have
positive minima on the whole compact λ interval. Their sizes may
depend on n; no pre-n geometric separation is claimed.

The outer nodes Y_t(θ_i,φ_j), other than p0, remain distinct. The
feedback endpoint Y_t(θ_*,0) is different from all those nodes, by
the half-grid offsets and injectivity of the torus parametrization.
All endpoint separations have positive compact minima. There are
exactly n² physical rows, including the same one horizontal feedback
row as the initial affc design. No channel is added or deleted along
λ. The row ζ0 is not claimed to solve a feedback equation at t>0.

## SP4. Correlated source defect, real symmetry and finite recovery

Define D_t as in S. The omitted raw-plus-perturbation row satisfies
  P_t,y_p0(t) r_p0(t)^T=s²D_t+O_Y_plus(s³),
uniformly in t; the limiting angular coordinates of p0 are exactly
(θ_*+π,π), and its angular error isO(s). The neighbor w differs
from p0 byO(s) in source labels, so
  P_t,y_w(t)r_w(t)^T=P_t,y_p0(t)r_p0(t)^T+O_Y_plus(s³).
The perturbation total costsO(s^8). The fixed feedback row costs
O(s^8) because its complete Poisson kernel is uniformly bounded in
the exterior observation norm. Combining these estimates with
(P3.1), and retaining the third column, gives
  H_λ=H_t^0-a_def(λ)s²D_t+O_Y_plus(s³).                 (P4.1)
Every fixed λ derivative obeys the same order bound, since the
continuum kernels/profiles are smooth uniformly before n and the
perturbations/feedback rows are constant. Constants for different
derivative orders are separately finite; there is no simultaneous
smallness claim for infinitely many seminorms.

For a column map H in a fixed neighborhood of H_t^0, set
  N(H)=-Im(c0*b(H)), E(H)=||H^infinity c0||²,
  ρ(H)=N(H)/(kE(H)).
Point evaluation of the complete far field is bounded by its H²(S²)
norm. The full Gram is a continuous quadratic map of these columns.
The compact continuum family has E bounded below, so ρ has bounded
first and second derivatives on one common column neighborhood,
independent of n. Equation(P2.2) says ρ(H_t^0)=1 exactly, for every
actual moving outer field. Differentiating this quotient in the
column direction D_t gives r_t in S. Taylor expansion of the linked
map in(P4.1) yields
  ρ_λ=1-a_def s²r_t+O(s³),
  P_tg_t-ρ_λH_λc0=a_def s²(D_tc0+r_tP_tg_t)+O(s³).     (P4.2)
The same expansion with each fixed number of λ derivatives follows
by the chain rule and the uniform higher derivatives of the quotient.
Equation(P1.5) identifies the left side with the ACTUAL target source
residual. Thus all order-one movement of the actual W_t,V_t,P_t and
trace cancels before an estimate is made. This proves(S1), including
its original-load and passive correction, and is the new mechanism.

For large n, (P4.1) and the uniform Gram gap imply
G_λ≥g0I/2, 3/4<ρ_λ<5/4. Real symmetry of G_λ was proved in P2
for the complete real boundary measures. Write c=ρc0=x+iy,
b=u+iv, X_c=[x,y], Y_c=[u-kGy,v+kGx],
Q_c=X_c/ρ, R_c=Y_c/ρ. Here ρ>0, Q_c^TQ_c=I_2. The exact
definition of ρ gives
  Im(c*b)+k c*Gc=0.                                     (P4.3)
It follows by expanding the one off-diagonal entry that Q_c^TR_c
is real symmetric. Define the entire real3×3 symmetric target
  A=R_cQ_c^T+Q_cR_c^T-Q_c(Q_c^TR_c)Q_c^T.               (P4.4)
Multiplication gives AX_c=Y_c and hence (A-ikG)c=b. In particular
the last row of the equation is satisfied using the actual third
column/load and all cross terms; c3=0 is not removal of that mode.
All six entries are implemented by the same six real root controls.
The imaginary part gives ||(A-ikG)^-1||≤2/(kg0). Thus the coefficient
selected by the physical passive source equation is exactlyρc0.
The formula at λ=0 is the identical affc interpolation formula.

Choose n large enough, still divisible by4, that the zeroth-order
remainder in(P4.2) has norm≤s²L0/512 in Y_plus, in addition to the
uniform Gram/passive/initial feedback conditions. This choice is
possible because its constant is independent of n. No h-dependent
recovery factor appears. The source conclusion is now proved before
constructing or taking the scale of a thin physical channel.

## SP5. Complete moving routes, with the reference cavity fixed

The finite direction tracks ξ_p(λ) are smooth maps into S². Their
union, together with the fixed feedback direction, has area zero:
cover a smooth curve of finite length by O(η^-1) disks of radiusη
and letη tend to zero. The union is compact, so its complement is
a nonempty open set. The tracks also avoid the poles by P3, so first
choose disjoint sufficiently small polar caps whose closures miss
all tracks. Choose a closed spherical disk Q strictly in the
complement of the tracks and these caps, with positive distance
from them; a smaller
open disk supports the control cutoff. The six original quadratic
profiles on Q have positive Gram: a quadratic form vanishing on an
open subset of S² vanishes on all of S² by its polynomial identity,
and then its symmetric matrix is zero by evaluating on the coordinate
axes and their pairwise sums. Compactness of the unit sphere in
Sym3 gives a positive lower eigenvalue. These are the original six
profiles, not additional controls. Choose their fixed radial collar
inside the uniform C_t-to-K0 clearance.

At λ=0, choose the n² disjoint normal-ended routes required by the
accepted be009/affc construction, from x0+(z1/k)ξ_p(0) to y_p(0),
avoiding Q and the prescribed exposed-zero neighborhoods except
their own permitted mouth collars. The construction in be009 P3
applies to any finite distinct endpoint list: first take disjoint
short normal segments inside the cavity-to-housing region, connect
their inner ends by polygonal arcs, perturb vertices in dimension3
so finitely many one-dimensional arcs are disjoint, then smooth the
corners in disjoint balls. Avoiding the finite protected sets is
possible in that connected three-dimensional region. Choosing all
arcs first and then the positive tubular radii gives positive
clearances and no unintended wall contacts. No numerical uniform
lower clearance as n→∞ is asserted.

We give a whole-interval transport of the CENTERLINES only, so
pointwise route existence is not being substituted for I2. First
move the housing by a normal-collar isotopy. For fixed y∈Γ_0 write
X_t(y)=F_ty, n_t(y)=F_t^-Tν_0(y)/|F_t^-Tν_0(y)|. On a small
uniform two-sided collar of Γ_t prescribe the time-dependent vector
field
  V_t(X_t(y)+r n_t(y))=∂tX_t(y)+r∂t n_t(y).
Multiply by a cutoff equal to one on a smaller collar and extend
by zero outside a larger one. The normal-coordinate representation
is unique by the compact positive reach. Its flow J_t satisfies
  J_t(y+rν_0(y))=X_t(y)+r n_t(y)
on the smaller collar, because this curve solves the prescribed
ODE with the correct initial value. The collar widths are chosen
below the cavity and original-B gaps, so this field is zero near
K0/control support and near∂B. It maps C onto C_t and preserves
straight normal outer route collars with their lengths.

For the inner endpoints use a smooth tangential vector field on S²
equal to ξ_p'(λ) at each ξ_p(λ), supported in small disjoint moving
disks about them and zero near Q and the selected polar caps. Such
disks have one common positive
radius after the row curves have been fixed. Extend ξ_p'(λ) smoothly
within its disk using a local tangent frame and projection, and sum
the disjoint contributions. Its flow S_λ maps each initial direction
to ξ_p(λ). In a fixed cavity collar extend radially by
  x0+rω ↦ x0+r S_λ(ω).
It preserves K0 as a set, is identity near the controls, and sends
every radial straight inner endpoint segment to a radial straight
segment. A radial cutoff extends the corresponding vector field
to an ambient isotopy supported away from the housing collar.

Compose these two disjoint-collar isotopies, using t=t(λ), and apply
the resulting smooth ambient diffeomorphism to the initially chosen
centerlines. Their interiors stay in C_t\closure K0, they remain
pairwise embedded and disjoint, and both endpoint collars remain
straight and normal. The full routes stay separated from the fixed
control support. At no point have we applied this map to define a
physical thin tube. After the centerlines are fixed, their actual
arclengths ℓ_p(λ) in coordinates z=kx are integrated from their
nonzero speeds. Reparametrization by these arclengths is smooth,
since the speeds have a compact positive lower bound.

Here are explicit definitions of all needed geometric constants.
Take the infima over p,λ of row norm, length, straight-collar length,
endpoint separation and distance to the control support. For mutual
and unintended-wall distances exclude only the already declared
endpoint collars; take compact infima there. For nonlocal self-
separation exclude a fixed small arclength neighborhood of the
diagonal, using the initially chosen parametrizations and their
uniform speed bounds. Each infimum is positive: the diffeomorphism
and its inverse are uniformly Lipschitz and the corresponding
initial distances are positive. A uniform tube radius follows from
these nonlocal bounds and the bounded curvatures of the smooth
compact route family. Define derivative constants as suprema in
these finitely many smooth charts. They are finite and independent
of h, though dependent on this n and the avoidance choice.

Extend each straight endpoint collar a fixed short distance through
its wall into the corresponding fluid before defining distance, as
in the original be009 construction. Thus no nonsmooth distance to
a terminated arc is used at a junction. The actual circular tube
functions use Euclidean squared distance to these extended final
curves in a smaller uniform tubular neighborhood.
Distance is smooth there by the normal exponential coordinates and
their positive Jacobian. Choose smooth extensions with cutoffs in
these neighborhoods; at λ=0 choose exactly the extensions used to
define the initial affc design. The housing function near its wall
is G_C,0(F_t^-1z), with the original material-positive torus function
G_C,0 and compatible smooth extensions. The cavity function is the
fixed (|z-kx0|²-z1²)/(2z1). At every mouth, a route is normal to its
wall, so the wall and lateral tube gradients are orthogonal in the
limiting rim coordinates, with a uniform positive angle after h is
small. There are no triple contacts by the positive separations.
These functions and the original fixed smooth minimum meet I3.

## SP6. The one-path428 consumer and exact initial binding

All objects in I1 are now supplied: C_t has a compact analytic
embedding with positive reach, K0/control/observer margins and
bounded derivatives. P3 and P5 supply every part of I2, including
whole-interval nonzero real rows, distinct directions, protected
control patch and actual normal-ended routes. P5 supplies I3 with
literal circular tubes. P2 supplies I4 using the actual sealed
housing solver, physical-area Poisson kernels, their source
derivatives and smooth protected off-diagonal conormal kernels.
No zero-chart conclusion from I4 is used. P4 supplies I5 with the
ACTUAL full Gram and the real symmetric target, original load and
all three source equations. For I6 use (P2.3) with the original
fixed B and gap3δ/4. This is only the fixed containing body in that
optional predicate. Our physical comparison is separately against
U_Bt; it does not invoke428's fixed-B comparison as a moving-B
theorem. The approximation of U_D by V_t+H_λc_λ is independent of
which target field is subtracted from both sides.

Apply accepted428 at its ONE smooth path scope, with λ∈[0,1].
Use its complete cell constant, radius calibration by the ACTUAL
ℓ_p, and its full three-moment weak system and roots. Its conclusions
give a uniform normalized C0 error E_plus(h)→0, the unique small
smooth real root u_h(λ), and the legality/cost conclusions. All the
input constants were supplied before h; the theorem is not being
used to manufacture an unsupplied geometry. The symbol θ_h in this
packet is exactly its t_h=h³exp(-μ/h).

Fix the positive tolerance s²L0/512. Select one positive h_* for
which E_plus(h_*) is at most this tolerance and all other428
thresholds hold, together with the original affc initial/corridor
thresholds and the small-mouth area condition in P8. These are a
finite intersection of eventual conditions for the one finite
design. The first sufficiently small dyadic h is an existential
selection rule. No rate for the cell modulus is claimed. In
particular no product of E_plus(h) with an unbounded h-dependent
recovery factor is required: the source factors L_plus/L0 and
5/4 were fixed before n,h. All modes and the full background
are retained in the actual428 representation at the same root.

At λ=0, t=0 and a_def=1. Hence the initial housing, every ordinary
perturbed row and endpoint, the fixed feedback row and endpoint,
the complete matrix A_0, entry directions, routes and lengths are
exactly those of the INITIAL affc τ=0 construction just selected.
The same cavity modes, six controls, moment functionals, defining
functions and extensions, smoothing kernel/width and h_* are used.
The radius formulas coincide entry by entry; thus the untuned
material and full weak forms coincide. Their equations
Re Z=θ_h*²A_0 are identical and their roots belong to the same
small uniqueness ball. The actual root and material therefore
coincide. This invokes the exact binding of428 P8, not equality
only of limiting fields. Taking a smaller allowed continuation
width to define δ happened at the joint INITIAL stage and is not
a post-update change of gap, scale or seed.

The physical path D_λ is generally different from any affine image
of D_0. The reference cavity is fixed except for T_u_h(λ), the
routes have actual new arclengths, cross-sections are literal
circles, and their full rounded junctions are defined anew. The
smooth ambient flows used to PRICE that already defined family
are not its physical definition.

## SP7. Original-e amplification and recovery, with all physical terms

Let S0=s²L0. Combining(P4.2), its selected source remainder and the
actual428 C0 error at h_* yields, in Y_plus and hence in X,
  ||R_λ-a_def(λ)s²L_t(λ)||≤S0/256.                     (P7.1)
This single estimate includes source quadrature, missing/surplus
rows, small perturbations, fixed initial feedback, passive scalar,
full Gram/load, all modes, actual complementary background, root
and moving aperture effects. It does not differentiate any C0
transfer statement. The actual U_Bt appears on both sides of the
subtraction and is the field constructed in P1.

At λ=0, ||a_def s²L_t||_X=S0, so
  255S0/256≤e0≤257S0/256.
Everywhere a_def≤1 and ||L_t||_X≤5L0/4, giving
  ||R_λ||_X≤321S0/256≤(107/85)e0.
At λ=1, a_def=1/16, giving
  ||R_1||_X≤21S0/256≤(7/85)e0.
Everywhere a_def≥1/16 and ||L_t||_X≥3L0/4, giving
  ||R_λ||_X≥11S0/256≥(11/257)e0.
The Y_plus estimate follows from the same(P7.1) and L_plus.
Thus a finite macroscopic movement T chosen before the residual is
paid relative to the original e0, including the first-half movement
and the second-half recovery. There is no order-one preparatory
error hidden in a new reference residual. This is a positive finite
comparison, not a lower bound inferred from the full inverse norm.

COST_LEDGER.md is part of this argument. It specifies the finite
wall, tube, root, moment, area, normal, inverse and regraph prices
by the explicit428 recurrences and by the outer cutoff map. Their
dependence on n,h_* is recorded and can be large. The two bodies
remain different because D_λ⊂C_t⊂⊂B_t with gap≥δ. No price
comparison for a subsequent target controller is inferred merely
from finiteness of these quantities.

## SP8. Exact thin-class screen and the limitation of this component

The original thin toroidal layer has the be009 slice estimate
  ∫|∇v|²≥(21/40)π²δ^-2∫|v|² for v∈H¹_0(B\closure C).
For the affine layer substitute v∘F_t in this inequality. The
Jacobian is constant and the least energy singular factor is
(1+t)^-2, so its first Dirichlet Rayleigh quotient is at least
  (21/40)π²/[δ²(1+T)²]>k².                              (P8.1)
This uses δ≤1/(4k) and T≤1/160, both fixed at INITIAL selection.

Take h_* small enough that the total areas of all complete moving
aperture caps are less than half the minimum housing area. For
example m C_cap h_*²/k²<min_t area(Γ_t)/2 suffices using the
uniform cap charts from428. Away from those caps the one-active
smooth-min identity and the control support imply that ∂D_λ equals
the exposed analytic housing Γ_t on a nonempty open patch.

If an equal-FF4 pair occurred anywhere in this implemented class,
Rellich equality and continuation in the connected G_Ct would
give U_D=W_t there. Its zero trace on that exposed patch forces
g_t=0 on the patch. The continued W_t is analytic near the connected
analytic Γ_t; analytic identity therefore gives g_t=0 everywhere
on Γ_t. W_t then has zero trace on both layer walls. By(P8.1) it
vanishes in the layer, hence the actual exterior U_Bt vanishes by
unique continuation, contradicting its original unit plane wave.
This is a screen of the entire specified thin analytic-housing
implementation, including varying its finite rows and six targets
while retaining its structural hypotheses. It is not a theorem
about every allowed full-wall continuation.

Accordingly the finite comparison(P7.1) does not qualify H. The
implemented class would need a larger paid architecture to be an
eventual exact-root controller. The broad geometric envelope alone
does not supply that architecture. Conversely, this screen does
not require every finite root-free guard of a different controller
to execute an escape excursion. The precise distinction and the
missing next-input tests are stated in CLASS_SCOPE.md. In particular
no output conormal-zero chart is established by the frozen initial
feedback row, so it cannot be silently used as the receiver for a
next phase-controlled correction. The candidate is the finite
moving-B source/physical component above, not an automatic successor
or a full H assertion.

## Source-stage full cost ledger (internal to the proof)

# N56 — complete finite cost and source-transfer ledger

AUTHOR_UNVERIFIED consumer. Accepted428 supplies the finite physical
cost recurrences after P6 checks its inputs. No physical derivative
is inferred by differentiating its C0 error. All constants below
are attached to the ONE selected path, not a controller rectangle.

## Selection order and source budget

1. Fix k,d,unit p, X,Y_plus,45/k weak sphere,44/k support and the
original K0/modes. Select the cutoff affine direction, weak inverse
perturbation interval and the factorial-analytic estimates. Obtain
T_pre and ε_* before δ,n,h or a residual.
2. Select INITIAL δ≤min(ε_*/16,1/(4k)), the housing C, θ_*, the
continuum kernels/profiles, positive Gram and E margins, and L0>0.
Select final T by the stated continuum inequalities and T≤kδ/160.
This is the declared nonzero motion size, independent of e,n,h.
3. Declare the smooth ONE path t(λ),a_def(λ). The continuum estimates
give C_R and all separately finite parameter/source derivative
constants. Select one n divisible by4 with C_R s≤L0/512 and all
initial source/passive requirements. The all-time perturbation
choice has total size≤s^8 and does not enlarge C_R.
4. Select the constant perturbations, initial ζ0, protected Q and
the original six controls, initial routes, full route isotopies,
lengths and defining functions/extensions. These choices are made
before h. Define the finite geometric/source input constants below.
5. Select h_* once by the complete428 and initial affc inequalities,
including E_plus(h_*)≤s²L0/512, positive tube scales, and the total
small-mouth area test. No later h,δ,n,channel-count or incident change.

Let S0=s²L0. Source error≤S0/512 and physical error≤S0/512 give
total error≤S0/256. Since e0≥255S0/256, each individual error is
≤e0/510 and their sum is≤e0/255. These are comparisons with the
same actual ORIGINAL residual; e0 was not increased by preparation.
The source recovery factor uses ||L_t||≤5L0/4 and a_end=1/16,
and is independent of h. No unbounded amplification times E_plus
is hidden in the selection. Physical max/end factors are107/85
and7/85. The protected source-chart tolerances of428 are not used
at the moving output; the initial affc chart thresholds are included
only to bind the original initial design.

## Geometry and actual data constants, all before h

Define a_min,a_max from the minimum/maximum of all real row norms;
d_in,d_out from the minimum pairwise cavity/outer endpoint distances;
d_Q from the minimum distance of complete routes to the control
collar; d_wall and d_mut from unintended-wall and mutual-route
distances outside the declared endpoint collars; d_self from the
minimum self-separation after excluding a fixed local arclength
neighborhood; r_tub from the common tubular radius; ℓ_min,ℓ_max
from actual dimensionless lengths; ℓ_end from normal-collar lengths.
P3–P5 prove all these are positive. Their values may depend on n.
For each fixed j let M_j be the sum of the relevant finite C^j norms
of embeddings, route charts/inverses, endpoints, defining functions,
extensions, cutoff isotopies, rows, source targets and parameter
derivatives, taken on the declared compact domains. Define
B_beta=max_p,λ|β_p(λ)| and include each fixed derivative of β in M_j.
There is no assumption that these constants remain bounded as n grows.

The six-control quadratic Gram on Q has minimum eigenvalue g_Q>0.
Let J_root be twice the norm of the inverse linear six-entry cavity
tuning map from be009/428. The full source Gram is≥g0I/2, proven
before h; every cross term is present. K_P,0,K_P,1 are the actual
sealed-housing Y_plus kernel and first source-derivative bounds
from P2, with separately finite conormal/off-diagonal bounds at
each fixed required order.

The physical moving-B gap is≥δ. The fixed-B auxiliary428 gap is
≥3δ/4. The original cavity clearance is>3/k before the small motion
and has a fixed positive remainder after it. All walls and routes
are within41/k; ambient supports are inside44/k. The full continued
layer lies withinε_*/8 of ∂B_t, leaving a uniform positive collar
margin. This is a local collar only, not a deep receiving domain.

## Radius, rounding, full roots and physical field error

For θ_h=h³exp(-μ/h), use the actual calibration
r_p=ℓ_p h(1+hβ_p), β_p=μ^-1log(|a_p|/[γ_cell sqrt(3/(4π))ℓ_p³]).
Require hB_beta≤1/2. Then physical radii≥ℓ_min h/(2k), while
3ℓ_max h/2 plus h²/100 is taken below fixed safety fractions of
r_tub,ℓ_end,d_in,d_out,d_mut,d_wall,d_Q,d_self. The positive
gradient-angle and no-triple-contact conditions are those proved
in P5. The smoothing kernel and its width are the original ones.

Accepted428 supplies M_W for the three-moment complement, M_TV for
the complete normalized aperture measures, cap diameter d_ap≤C_ap h/k,
and uniform mass modulus e_mass(h)→0. Define, using its notation
and the ACTUAL supplied g_*=g0/2,
 e_H=√3(K_P,0 e_mass+K_P,1 d_ap M_TV),
 Δ_b=C_emb e_H,
 Δ_G=(2F_*+e_H/(4π))e_H/(4π),
 e_c=2(Δ_b+kΔ_G C_c)/(kg_*),
 E_plus=C_bg K_P,0 h³+e_H C_c+(H_*+e_H)e_c.
Here C_c=sup|c_λ|, H_*=sup||H_λ||Y_plus, and F_*=sup||F_λ||op.
Require Δ_G≤g_*/2, E_plus≤S0/512 and all root/complement/receiver/
cell thresholds in428 AppendixA, as well as the initial affc tests.
The same-root solution uses all moments, full load b_h=4πF_h(-d),
Z=Re Z-ikF_h*F_h and the complete background v_h. In particular the
actual third coefficient is retained even when its limiting target
is zero. The full inverse bound is
 M_full(h)≤C_data[1+2/(kg_* θ_h²)].
This large finite upper bound is charged, not used as a lower bound.

## Entire boundary, normal, area, moment and root costs

On the literal untuned smoothed-min boundary let G_h,λ be its full
defining function. Use the actual428 velocity construction: on
one-active pieces solve dG(V)=-∂λG; at a housing/tube junction
use V=H^T(HH^T)^-1b, with H the two gradient rows and b their
negative parameter derivatives; at an inner junction the cavity
equation has right side zero. The angle bound controls the inverse.
Cutoffs and partitions preserve these linear equations. Hence
the velocity includes ALL rims, channels, housing and cavity mouths.
For a tube-only active function,
 ∂λG_p=(∂λdist²)/(2r_p)-(1+dist²/r_p²)r_p'/2,
 r_p'=hℓ_p'+h²(ℓ_p'β_p+ℓ_pβ_p').
These formulas retain actual length changes and radius changes.
A derivative of orderj of the smooth minimum costs at most a
constant times(h²/100)^(1-j). Define v_j(h) as the sum of suprema
of the explicit chart formulas and their derivatives throughj.
They are finite functions of h and the pre-h input constants,
with possible powers of h^-1; they do not depend on a successful
physical residual. This is the constructive428 P7 cost recipe.

For the resulting untuned flow Φ_h,λ, use B_1≤exp(∫v_1),
B_0≤∫v_0 and, for j≥2,
 B_j(t)≤exp(∫_0^t v_1)∫_0^t
  Σ_(partitions π,|π|≥2) v_|π|∏_(E∈π)B_|E|.
Reverse time bounds the inverse; parameter derivatives obey the
same differentiated flow recurrence. These are finite full ambient
costs over the whole interval, not just endpoint displacements.

The transported moment density on fixed K0 is
φ_i(Φ_h,λ(x))det DΦ_h,λ(x), since the flow preserves K0 as a set.
Its derivatives include BOTH composition and Jacobian. Use the
complete saddle operator T=[B ℓ^T;ℓ 0] with the exact moment right
inverse, and differentiate T^-1 by
 ||(T^-1)^(r)||≤||T^-1||Σ_(a=1)^r binom(r,a)
                         ||T^(a)|| ||(T^-1)^(r-a)||.
Mixed λ,u versions supply F_ab(h), bounds for derivatives of
Re Z-θ_h²A_λ. For U_r bounding |u_h^(r)|, set U_0=C_root h³ and
for r≥1 take the explicit implicit-differentiation recurrence
 U_r≤J_root Σ [r! F_(a,Σb_j)/(a!∏_(j<r)b_j!(j!)^b_j)]
                         ∏_(j<r)U_j^b_j,
where a+Σ_(j<r)j b_j=r. The term containing the rth root derivative
has been moved left. Thus ∫|u_h'| and every fixed mixed derivative
are charged; small root amplitude does not imply small velocity.

The actual physical ambient map for D is
 Ξ_λ=T_u_h(λ)∘Φ_h,λ∘T_u_h(0)^-1.
Use the composition/product rules with these recurrences to define
each finite C^j cost of Ξ, its inverse, velocity and parameter
derivatives. If n_0 is the initial complete D normal, then
 n_λ(Ξ_λx)=DΞ_λ^-T n_0/|DΞ_λ^-T n_0|,
 dS_λ(Ξ_λx)=det(DΞ_λ)|DΞ_λ^-Tn_0|dS_0.
The physical normal speed is ∂λΞ_λ·n_λ. Its every fixed C^j and
integrated cost follows from the displayed inverse/flow bounds,
so neither normal normalization nor physical area is omitted.

For the physical outer B_t use Ψ_t from P1, composed with t(λ).
Its derivatives and inverse follow from the fixed cutoff, |t|≤T,
||DΨ-I||≤1/4 and the finite derivatives of σ. On the complete
wall its velocity is t'(λ)y1e1 at F_ty, with true normal(P2.1).
Thus f_B=t' y1 e1·ν_Bt, and its wall/area/normal/C^j costs are
finite constants fixed before n,h. The conormal used is the
actual q_Bt from(P1.1) and(P2.1). The motion is supported inside44/k.

## Reach, regraphs, fields and exact unclaimed budget

Accepted428 gives complete reach≥c_geo h_*²/k and connected
one-sided boundary of genus m, with connected material and own
exterior. The control displacement of orderh³ occurs on its
separated fixed support; the positive reach and gap persist.
Let r_re=c_geo h_*²/(8k), and V_0,V_1 bound the actual full D
velocity in C0,C1 from the preceding recurrences. A number of
normal regraphs greater than
 1+(1+V_1)/log(5/4)+8(1+V_0)/r_re
suffices by428 P7; each chart has derivative displacement<1/4
and height<r_re/4. Differentiate its inverse projection relation
to bound every specified regraph derivative. The outer wall has
its own fixed positive reach and the same construction, or one
small normal-graph chart after the INITIAL T restriction.

Actual full fields and conormals are priced using M_full(h_*),
the entire finite wall atlas, and the inverse/coefficient derivative
recurrences, followed by the local elliptic estimate at each finite
order. This includes the full cavity/channel fluid, actual q_D,
actual q_B, and parameter derivatives of both original-plane solves.
The coefficients may carry negative powers ofθ_h and h. No upper
bound so obtained is relabeled a sharp tangent estimate or a
residual-proportional control price. Every used observation is
the SAME fixed X or Y_plus; there is no norm rescaling or cropped
far-field data and no unpriced inward observation recovery.

The candidate pays a finite physical path and its original-e
maximum/recovery. It does not prove these possibly large geometry
costs fit a later H price/reserve test, nor that the output has a
nondegenerate exposed q chart or an affordable receiver. These
are actual uncompleted requirements, not consequences of finiteness.

## HP1. Order of choices and the exact input being carried

All claims of the source component are proved inside this manuscript
in SP1--SP8 and its full cost ledger. They have not been promoted
from GM a016891bbc423749 to a fact. The accepted inputs used there
are affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f and
428d11a65fe08077 at their stated scopes. The only additional
accepted input here is ac6edaca56e3ddfa, specifically its actual
small-gap profile and complete outer forward estimates. We do not
apply its controller theorem to a state missing its q-zero tests.
Instead HP4--HP7 prove the ordinary receiver declared in B.

SP1 first produces its common collar and a preliminary parameter
interval from the original actual B_0 field. The profile and
prospective theta_* in ac6 S3--S6 depend on the same original
q_B0, its physical Poisson kernel and the fixed master norms.
Its small-gap conclusion applies for every sufficiently small
positive delta after the finite polynomial has been fixed.
Consequently impose also delta<=epsilon_*/16, delta<=1/(4k),
and all SP1 initial collar conditions, and then freeze delta.
The native phase inequalities for g_0 hold for this SAME theta_*.
The L in ac6 S2 is exactly the t=0 L of SP2: their physical area,
source node, three profiles, load, full Gram and passive derivative
are identical. Thus (H1) holds for this jointly chosen source.
No value of n,h or an actual endpoint enters this choice.

Take the fixed outer collar and forward constants from the generic
normal-height neighborhood in ac6 S7--S9. Its proof sections
5.1--5.4 concern the complete outer problem independently of D.
Increase its inverse and strong-field/conormal upper bounds by
a factor two when declaring K_B,H_B,Q_B, to retain strict margins;
the already proved response bounds remain valid. Equations (H3)
are therefore used with exactly their proven hypotheses. Set e_*
by (H4). These choices also precede n,h. The whole complete inner
inverse is not being omitted; its later value determines K_I and
the cost of an inner motion, but not this outer-only response price.

## HP2. The honest affine-to-normal chart and eta precision

Let pi be nearest-normal projection to Sigma on a fixed tubular
neighborhood. For sufficiently small |t| the map
m_t(y)=pi(F_t y), y in Sigma, is a diffeomorphism of Sigma.
Here is a quantitative justification that uses no microscopic
inner reach. On finitely many smaller coordinate disks the
derivative of m_0=I has a positive smallest singular value.
Uniform C1 closeness preserves a lower bound on these disks by
the mean-value estimate on convex coordinate subdisks. Pairs of
points outside the corresponding diagonal neighborhoods have
positive image separation at t=0; C0 closeness preserves it.
Thus m_t is globally injective and locally invertible. Its image
is both open and compact in connected Sigma, hence is Sigma.
The initial tubular distance bound ensures pi is defined everywhere.

For z in Sigma define

 b_A(t)(z)=(F_t m_t^{-1}(z)-z).nu_0(z).                 (HP2.1)

Nearest-normal projection means F_t m_t^{-1}(z)
=z+b_A(t)(z)nu_0(z) exactly. The graph is the complete boundary
of B_t, and its material side agrees by the ambient isotopy.
The analytic torus, pi and the local inverse theorem show that
b_A(t) is real analytic on Sigma. Smooth parameter/spatial
derivatives follow by differentiating m_t composed with its
inverse. The finite product/partition inverse recurrence of
ac6 proof (5.11), now for m_t, supplies constants A_j with
||b_A(t)||_Cj<=A_j |t| for each fixed j on a smaller fixed interval.
The affine cutoff map and this graph map describe the same actual
body. Their coordinate transition and inverse have all finite
costs obtained by composition of these recurrences; they agree
with the identity on the observer. No field has been transported
and relabeled as the actual new Helmholtz solution.

By SP1--SP2, t maps to L_t in Y_plus smoothly on a continuum
interval fixed before n. In particular C_L=sup||partial_t L_t||_X
is finite there. By (H3), the response variation is at most
C_mix A_6 t. All previously required strict continuum margins
hold after a sufficiently small fixed shrink. Choose a positive
T, for example the first dyadic subinterval of T_pre satisfying
all those margins and

 A_6 T<=r_B/32, C_L T<=eta ell/64,
 C_mix A_6 T<=eta v_0/64.                              (HP2.2)

Zero constants impose no restriction. Positivity of ell,v_0,eta
proves that some such T exists. This is the only final selection
of T; it remains fixed when n,h and the inner caps are selected.
The outer chart radius and every constant in (HP2.2) have already
been obtained from continuum physical problems.

The normal projection is J-equivariant, because Sigma and its
normal are J-equivariant and F_t commutes with J. Therefore m_t
is J-equivariant and b_A(t) is J-even. This fact will distinguish
an actual recipient output from all affine source targets.

## HP3. One compatible finite design and its actual residual

Apply the entire construction SP3--SP6 on the interval just fixed.
Its source error is C_R s^3 in Y_plus, with C_R independent of n,h,
including the permitted total s^8 row perturbations and the
initial fixed feedback row. Choose one n divisible by four large
enough for every original source condition and the two n
inequalities in (H6). Then choose the constant all-time row
perturbations, feedback, protected Q, six original controls and
the complete moving centerlines as in SP3--SP5. Their finite
geometric constants may depend on n and do not enter (HP2.2).

One extra geometric marking is useful for the effective-class test.
The top housing circle has labels theta=pi/2 and arbitrary phi,
with physical x3=a-delta for every t. The outer mouth labels are
a finite fixed list of (theta_i,phi_j) plus (theta_*,0). Choose a
phi_top distinct from the finitely many labels on this circle.
The compact trajectory F_t Y(pi/2,phi_top) has positive distance
from all mouth trajectories, by the injectivity of each F_t and
the positive least singular value on the whole interval. A small
closed surface disk about this trajectory remains separated.
The routes have no other housing contact. Require the complete
aperture caps and the h^2 rounding neighborhoods to miss that
disk. This is an eventual small-h condition for the fixed finite
data, not a displacement of any row, source or cavity.

Next choose one positive h_* satisfying every original affc
initial threshold, every accepted428 condition, this exposure
condition, and E_plus(h_*)<=S0 eta/2048. The right side is fixed
and positive BEFORE h. The qualitative normalized convergence
of accepted428 suffices on its ONE supplied smooth path.
No derivative of that convergence is used. All choices are
made once, before qualification; there is no later replacement
of an already qualified R30 or N56 instance.

The exact initial binding in SP6 identifies D_0 literally with
the selected affc tau=0 initial material. All real rows, endpoints,
routes, true arclengths, literal circle radii, defining functions,
extensions, smoothing, moments, six controls and small root agree.
At lambda=1, D_1 is the actual physical output of this SAME N56
formula. No receiving-state modification has yet taken place.
Its actual third coefficient, full complementary field, all
Gram entries, original load and all six root equations are still
in accepted428's physical error (S6), evaluated at the same roots.

For alpha=a_def(lambda), t=t(lambda), write

 R_lambda=alpha s^2 Obs L_t+epsilon_lambda,
 ||epsilon_lambda||_Yplus<=S0 eta/1024.                 (HP3.1)

Since alpha>=1/16, (H5) implies

 ||R_lambda-alpha s^2 L||_X<=alpha S0 eta/32,
 ||V[b_A(t)]-V_0||_X<=eta v_0/32.                      (HP3.2)

The second estimate deliberately weakens its /64 bound. To check
the angle without a relative-smallness omission, normalize the
first vector by alpha S0 and the second by v_0. The original
unit vectors have real pairing eta. The two errors have norms
at most eta/32. Their pairing is at least
eta-eta/16-eta^2/1024>=959eta/1024, and their product of norms
is at most (33/32)^2=1089/1024. Thus

 theta_lambda>=959eta/1089>7eta/8.                     (HP3.3)

This comparison uses the actual V[b_A(t)], including the new
q_Bt and new exterior operator. It does not use V_0 at the output.
Also

 0<(31/32)alpha S0<=e_lambda
          <=(33/32)alpha S0<=33e_*/256<e_*/4.          (HP3.4)

The stronger choices imply the weaker hypotheses of SP7
(total error <=S0/256 and ||L_t-L_0||<=ell/4).
Consequently its original-e bounds 107/85,7/85,11/257 remain
valid without changing their reference e_0. The entire first
half movement T and second half source recovery are included.

## HP4. A priori inner caps and the independent ordinary class

At this fixed h_* the source cost ledger and accepted428 give
complete ambient maps Xi_lambda from D_ref=D_0, their inverse
and derivative bounds B_j, complete reach >=r_s, and
M_full=C_data[1+2/(k g_* theta_h*^2)]. These are quantitative
upper bounds from the supplied finite family and positive h,
not success criteria involving its residual. They can be
declared before checking any C_ord test.

For completeness, if ||D Xi|| and ||D Xi^{-1}|| are bounded by
B_1>=1, change of variables gives

 ||u composed with Xi||_H1
       <=B_1^(5/2)||u||_H1<=B_1^3||u||_H1,

and the same bound for the inverse composition. Pulling a
physical inverse to the D_ref space therefore costs at most
B_1^6. This proves the K_s bound in (H7). Increasing B_1 to
cover all chart equivalences is a declared geometric price.
The source complete inverse is <=K_s=K_I/4. No complement-only
inverse or sealed-housing inverse has replaced this full bound.

Choose compact core arcs in the actual fluid channels of D_ref,
including short extensions into their endpoint fluid. They
are disjoint from its closed material and have positive
clearance c_ref. Their transported marks are Xi_lambda of these
arcs. Bi-Lipschitz distortion gives clearance >=c_ref/B_1=c_s.
Thus the ordinary channel predicate has a concrete physical
meaning even after the source's literal circular representation
is no longer used. It guarantees a positive fluid neighborhood
of every marked core. Source actual radius and reach bounds
remain available separately. There are finitely many channels,
with no later addition.

Here are the actual complete field/conormal caps. Put
Omega_ref=B_(45/k) minus closure D_ref and use the entire
zero-inner-trace H1 space on that domain. For an independent
Psi=Psi_D define F=D Psi, j=det F, A=j F^{-1}F^{-T}.
The pulled form is

 A_Psi(u,v)=integral_Omega_ref
       (A grad u.grad conjugate(v)-k^2 j u conjugate(v))
           -<Lambda_45 Tr u,Tr v>.                    (HP4.1)

The plane load ell_p is unchanged since Psi is identity near
the sphere. On the C6 map/inverse cap G_6, these coefficients
have finite W^{3,infinity} bounds and a positive ellipticity
lower bound depending only on G_6 and the fixed reference
charts. Their bounds are obtained from the derivatives of
det F and F^{-1}, using the product and inverse recurrences.
On the fixed nested complete fluid collars, the homogeneous
Dirichlet estimate of native 9c Part II gives

 ||u||_H4(W_D)<=C_reg(G_6)||u||_H1(Omega_ref).

This applies also to a full forced difference equation with
the additional H2 norm of its right side. It follows either
by the local estimate in that fact or its displayed
tangential-difference-quotient and highest-normal-derivative
proof; all atlas, separation and coefficient constants are
fixed. To make the extension from a small map ball to this
bounded map cap explicit, ||F||,||F^{-1}||<=1+G_6 and positive
det F give A>= (1+G_6)^{-5}I. Its W3,infinity coefficient
bound is a finite product-rule expression in 1+G_6. In a
flattened fixed collar, cutoff tangential difference quotients
in the Dirichlet energy identity control every second derivative
with a tangential index by the L2 forcing and H1 norm. Solving
the equation for the pure second normal derivative uses the
positive normal coefficient. Apply the same difference-quotient
argument twice more on nested collars; the commutator terms
use coefficient derivatives through order three, and recovering
the derivatives with two or more normal indices uses that same
normal coefficient. This gives the displayed H4 estimate with
only those uniform constants. It does not infer a large-map
inverse from 9c's small-map theorem: the FULL inverse is an
independent actual test and was proved for the source family.
In particular the inverse test <K_I bounds the actual
total-field norm by C_reg K_I||ell_p||. Define H_I to be twice
this bound, increased by one if it vanishes.

Because u=U_D composed with Psi vanishes on the complete
reference wall, its tangential derivatives there are zero.
With a_Psi=|F^{-T}nu_ref| one has exactly

 q_D composed with Psi=a_Psi partial_nu_ref u,
 dS_D composed with Psi=j a_Psi dS_ref.                (HP4.2)

Trace H4 to H^{5/2} for the first normal derivative and the
two-dimensional embedding H^{5/2} into C1 bound this conormal
by C_norm(G_6) C_reg K_I||ell_p||. Define Q_I to be twice
that bound, increased by one. These constants are finite
recipes, not assumptions about a favorable q_D. No division
by q_D, no zero stability and no source parametrization is
used. For every fixed higher order, the same coefficient
and elliptic recurrence gives a finite bound from the
corresponding map derivatives. We impose no infinitely
many extra smallness restrictions on h.

This proves every inner predicate with strict slack along the
source curve: its maps have norms <=B_6=G_6/4, its inverse
<=K_I/4, reach >=r_s, core clearance >=c_s, and its field
and conormal bounds are at most half their caps. The class
uses these same constants for arbitrary independent maps
passing the tests, not just for source maps. Actual field
tests are allowed to reject other inputs; no future success
appears among them.

For the outer tests, ||b_A(t)||_C6<=r_B/32 and the common
forward neighborhood proves the complete inverse and strong
field bounds, with the enlarged caps just declared. The
norm of V stays strictly between v_- and v_+. All source
bodies lie inside 41/k and have gap >=delta. Equations
(HP3.3)--(HP3.4) prove the residual and angle tests.
The geometry reserves have, for example,

 ||b_A||_C6+2e F_6^+/v_-<r_B/32+r_B/128<r_B/2,
 gap-2e F_0^+/v_->delta-delta/128>delta/2.

Both response reserves are <=1/256<1/16.
Thus EVERY source state, including its exact endpoint, passes
the predeclared C_ord tests. None of these tests requires a
source-state membership or an output conormal-zero chart.

## HP5. Complete ordinary control and first actual return

For an arbitrary C_ord input set v=||V||, theta=(R,V)_R/(ev),
a=tau theta e/v. Then 0<a<=tau e/v_-. Its reserve tests imply
that the whole segment b_o+uaf lies in the common outer
neighborhood and remains separated from fixed D by >delta/2.
In particular (H3) applies on the entire actual segment.
Write N_u=R(u)-R+uaV. Then

 ||N_u||<=M u^2 a^2<=u^2 tau theta^2 e/16.

The exact linear norm and both nonlinear error terms give

 ||R(u)||^2
 <=e^2-u tau theta^2 e^2
       [2-u tau-u/8-u^3 tau theta^2/256]
 <=e^2-u tau theta^2 e^2.                             (HP5.1)

The bracket is greater than one for 0<=u<=1,
tau=1/4 and 0<theta<=1. This proves the whole-path
maximum e and the fixed q in (H9). The final residual
is bounded below by

 e-av-Ma^2>=(3/4-1/64)e=47e/64>0.                    (HP5.2)

Now take the ACTUAL receiving input (D_1,B_T). By HP4,
e<e_*/4, ||b_o||_C6<=r_B/32, gap>=delta, and
theta>=7eta/8. The output height obeys
||b_o+af||_C6<r_B/32+r_B/1024<r_B/4, and the
gap is >delta-delta/1024>15delta/16. Its next-use
geometry reserves hold since

 ||b_o+af||_C6+2e_+ F_6^+/v_-
       <=r_B/32+(tau+2)e F_6^+/v_-<r_B/2,
 gap_+-2e_+ F_0^+/v_-
       >=delta-(tau+2)e F_0^+/v_->delta/2.

The inner body and every inner field/operator/mark are
literally unchanged; all six physical endpoint roots stay
the same. Their forward problem does not contain B as a
boundary, so moving B creates no inner retuning or drift.
Outer strong bounds follow from the common actual
neighborhood; e_+<=e and (HP5.2) give the residual cap,
positivity and both response reserves.

To pay the new angle let DeltaV=V[b_o+af]-V[b_o],
N=R_+-R+aV, and A=(R,V)_R. Then

 (R_+,V_+)_R=(1-tau)A+(R-aV,DeltaV)_R+(N,V+DeltaV)_R.

The first error divided by A is at most
L_resp tau e/v^2<1/16. Since ||V_+||/v<=17/16,
the second error divided by A is at most
(M tau e/v^2) tau theta(17/16)<17/1024<1/16.
Hence (R_+,V_+)_R>=(5/8)A. Using e_+<=e,

 theta_+>=10theta/17>=35eta/68>eta/2>mu.               (HP5.3)

This is the new actual q_B, area, normal profile, solver
and residual, as required by (H2)--(H3). Thus every
defining C_ord test holds again, with the SAME constants.
No generic all-input invariance is deduced. In particular
the next call is available at this output, but another
return after that call is not part of this theorem.

Concatenating this receiver step after the already paid
source path gives (H10) directly. The comparison reference
is the original e_0, not the smaller residual redefined
after some uncharged preparation. No change to n,h_*,
the old source endpoint, or the frozen affine T occurs.

## HP6. Complete costs on the concatenated path

The full source ledger reproduced above is part of this
proof. In particular it includes the actual B_t solve,
all rounded mouth and radius velocities, actual length
changes, moving moments, six root derivatives, complete
inverse, physical area and normal, ambient/inverse
composition and finite regraphs. It is not replaced by
an outer-only ledger on that first part of the path.

For the receiver path the actual complete operator on
the fixed pair space is A_D1 plus A_B[b_o+uaf].
The perturbation is 0 plus Delta A_B. Its inverse norm
is at most max(K_I,K_B), with the declared geometric
pullback factors when coordinates change. The outer
inverse perturbation and its two derivatives are the
ones in ac6 proof (5.2)--(5.6):

 u'_B=-A_B^{-1}A'_B u_B,
 u''_B=2A_B^{-1}A'_B A_B^{-1}A'_B u_B
                               -A_B^{-1}A''_B u_B.

The derivative of Obs U_B is exactly
-Obs E_B(q_B f[b_o]), by differentiating its complete
zero trace in Eulerian variables. Surface area uses
det(D Phi^B)|D Phi^B^{-T}nu_0|, and scalar conormal
uses |D Phi^B^{-T}nu_0| partial_nu0(U_B composed
with Phi^B). Their different roles are not conflated.
The unchanged sphere load and complete spherical
DtN retain every Hankel and FF4 mode.

For each fixed j, differentiating (H2) and its inverse
gives receiver ambient and inverse path lengths
<=C_B,j |a|, where C_B,j is a finite product/partition
expression in the fixed collar, f through order j+6,
and b_A(T) through the required orders. The inverse
recurrence differentiates Phi composed with Phi^{-1}=I;
its highest derivative is solved by the uniformly
invertible first derivative. Applying the same
recurrence to normals, area and nearest-normal
regraph projections gives their <=C_B,j |a| bounds.
Local elliptic estimates applied to the difference
equation give complete pulled field/conormal costs
<=C'_B,j |a|. The source endpoint b_A(T) has its
pre-n,h bounds from HP2, so these receiver constants
can all be fixed before n,h, separately for every j.
The inner contribution on this segment is exactly zero,
although its full inverse remains in the pair norm.

Use Xi_lambda as the inner reference map throughout
the source and Xi_1 thereafter. For the outer map
use (H2) with b_A(t(lambda)) in the source and
b_A(T)+uaf thereafter. The SP1 affine cutoff can
instead be used on the first segment; the transition
between these two representations is the priced
composition in HP2. If C_src,j denotes the source
ledger bound, a bound for the concatenated maps is
a finite product-rule polynomial in
C_src,i, A_i and C_B,i|a| for i<=j. Cumulative
normal/path costs add after those coordinate factors
are applied. The finite source regraph count plus
the complete outer chart transition and its local
regraphs suffices. It introduces no new physical
motion or source error.

The source gap is >=delta, the receiver gap is
>15delta/16, and its inner body stays fixed. Thus
the positive source radii and reach stay unchanged
on the receiver segment. Outer reach is >=r_out.
All support and observer clearances are fixed;
no new inward continuation is used by the receiver.
All material, complete-boundary and exterior
connectedness properties follow from the complete
ambient diffeomorphisms. Strict nesting gives
physical distinction at every point of the path.

## HP7. Real full-wall freedoms, with their actual inner price

Fix the receiving state or its first output. Write
E=D_1 and keep its actual outer B fixed for this
paragraph. All C_ord inequalities at this state
have strict margins, by HP4--HP5 and the doubled
strong-field caps. Take a two-sided collar of the
ENTIRE partial E of width
rho_E<min(r_s/8,delta/128,1/(4k)), inside 44/k.
For any prescribed smooth real normal velocity w
on partial E extend it by

 H_w(y+r nu_E(y))=chi_E(r)w(y)nu_E(y),
 Xi^w_z=I+z H_w, T_j(w)=||H_w||_Cj.                  (HP7.1)

The real parameter z is unrelated to h. For
z T_1<1/4 this is a global diffeomorphism, with
all inverse derivatives controlled by the same
partition recurrence. Its physical normal velocity
at z=0 is precisely w everywhere, including the
cavity and mouth walls.

The two complete ordinary derivatives have the exact signs
DR[w,g]=Obs E_D(q_D w)-Obs E_B(q_B g). Indeed differentiating
U_E=0 on the moving entire wall makes the Eulerian field
derivative have trace -q_E times its real normal speed.
It solves the homogeneous Helmholtz equation on the complete
own exterior and is outgoing; uniqueness identifies it with
-E_E(q_E times speed). Subtracting the two actual total
fields gives the displayed derivative. All normals,
conormals and physical-area operators are current ones.

Use the FULL actual E inverse M_E<=M_full in its
physical weak space. Matrix coefficient differences
in its own fixed chart give
||A_E,z-A_E,0||<=c_E z T_1. If
M_E c_E z T_1<1/4, the actual inverse is
<=(4/3)M_E and

 ||Obs(U_Xi^w_z E-U_E)||_Yplus
 <=C_Efor z,
 C_Efor=(4/3)C_Eobs M_E^2 c_E T_1||ell_p,E||.          (HP7.2)

For the H4 difference, apply the complete collar
estimate to
L_z(u_z-u_0)=-(L_z-L_0)u_0. Its H2 forcing norm
is bounded by C_E z T_6||u_0||_H4, including all
Leibniz terms. Together with the preceding H1
bound and (HP4.2), this gives finite constants
C_E4,C_Eq with pulled H4 and C1 conormal changes
<=C_E4 z T_6, C_Eq z T_6. The constants include
the full M_E, actual collars, coefficient and
normal factors. This is not an exposed-local
inverse and does not use source conormal zeros.
Each fixed higher derivative has the analogous
finite elliptic/product recurrence and a factor z.

There is also a constructive geometric tolerance:
on finitely many smaller Fermi disks keep the
normal-coordinate differential perturbation below
one eighth its reference smallest singular value,
and off the diagonal keep displacements below
one quarter the reference separated-pair distance.
This retains reach >r_s/2. Bi-Lipschitz constants
and the transported core arcs retain clearance
>c_s/2 after a further strict shrink. Composition
with Xi_1 preserves the declared reference C6
map cap when its finite margin is included.
All normal, area, map/inverse and regraph costs
are <=C_E,j z for each fixed j, using (HP7.1)
and the exact normal/area formulas (HP4.2).

Choose z_bar>0 as half the minimum of the finite
positive upper tolerances just described and the
following additional tests:

 z_bar<delta/128,
 C_Efor z_bar<mu e/16,
 every class field/operator/map/reserve variation
       <one half its already proved strict slack.    (HP7.3)

The last tests have finite Lipschitz constants:
inverse differences follow from the resolvent
identity; coefficient/H4/q changes were just
bounded; geometry follows from the Fermi estimates;
and residual, norm and reserve changes follow from
(HP7.2). They are inequalities for an explicitly
priced local forward problem, not a desired
affordable correction hidden as a hypothesis.
All tolerances are positive at the fixed n,h_*.

Since the outer body is fixed, V is unchanged.
The residual perturbation is at most mu e/16.
The base angle is at least eta/2=4mu, so the
new angle is at least

 (4mu-mu/16)/(1+mu/16)>mu.

The residual lies between (1-mu/16)e and
(1+mu/16)e<e_*; all other C_ord tests are
preserved by (HP7.3). Its path maximum is
<=(1+mu/16)e. Thus this is a paid available
inner motion. Its size may be very small and
depends on the fixed full inverse; this does
not shrink the previously executed affine T.

Take w=1 on the ENTIRE inner wall. The marked
top patch from HP3 is exactly the housing wall
with normal e3 at its center, since cavity
control is supported away from it. For any
0<z<=z_bar its normal image has center height
a-delta+z, with material on the inner side.
Local graph coordinates therefore give material
points with x3>a-delta. Every affine housing
C_t, 0<=t<=T, has x3<a-delta. The deformed
material is not contained in ANY of them.
This is an actual eligible release, not a
formal coordinate direction. It is not a
macroscopic escape from every possible
nonzero-field region.

For completeness, the outer freedom is also
full. A prescribed smooth real physical normal
velocity g on partial B[b_o] is represented
at its starting state by a reference height
direction
g composed with Phi^B divided by nu_0.nu[b_o].
The denominator has the positive chart bound
already proved. The complete matrix inverse
and mixed-direction formulas of ac6 section
5.2 give its finite local price. Together with
the strict class margins, a sufficiently small
positive interval stays in C_ord. For any
specified simultaneous inner and outer
velocities the two complete forward prices
add and the gap reserve is decreased by
the sum of displacements. This proves the
claimed full ordinary freedoms without
pretending that they all correct arbitrary
targets or share the outer-only price.

## HP8. The source class is actually left, and renewal is still open

The first recipient output has normal height
b_A(T)+a_R f, where a_R>0 by HP3. Its odd
part under J is a_R f, which is not zero.
Every affine B_t has J-even normal height.
Uniqueness of the normal graph therefore
precludes equality to any affine B_t in
the source implementation. If it retained
an open patch of B_T, equality of the two
graph heights would make f vanish on an
open set. A nonzero trigonometric polynomial
cannot do so: its real analytic Taylor
series and overlapping connected torus
charts would force it to vanish everywhere.
The optional full-inner branch in HP7
independently leaves every C_t containment.

These observations concern actual eligible
states and actual paid controls. They do not
assert that the full ordinary class avoids
every other exact-endpoint exclusion. Nor
does the finite transfer allowance in HP3
become an estimate relative to arbitrarily
small later residuals. At fixed n,h_* its
absolute O(s^3)+E_plus(h_*) allowance is
unchanged. After further updates the new
target need not keep the original angle.

The first unpaid estimate toward renewal
is control of the WHOLE evolving finite-h
physical residual by actual real full-wall
responses at a relative gain and cost that
remain useful along the trajectory, with
summable full geometry and positive channels.
Neither (H9) for eligible inputs nor first
return proves that estimate. This packet
resolves only the requested finite
correlated-to-ordinary receiving interface,
as an author candidate; it does not claim
renewed iteration or an exact CB pair.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# N57 bounded result

AUTHOR_UNVERIFIED complete candidate: finite handoff from the ACTUAL
correlated N56 source output to an independently defined ordinary
full-wall receiver. No native fact was submitted or created.

The proposed new result is the paid receiving interface, not another
source-only finite contraction. The complete N56 source/correction
argument and costs are reproduced inside the consumer. Both final
independent N56 reviews were read; neither reports an upstream gap
at its assigned scope. Those reviews are advice, not predecessors.

Choose the actual global real outer profile from the original field
before n,h. After choosing the one initial gap, shrink the affine
travel T once at the actual eta-dependent precision:
||L_t-L_0||<=eta ell/64 and
||V[b_A(t)]-V_0||<=eta v_0/64.
T remains strictly positive and independent of n,h. The affine
target has an honest ordinary normal graph on a chart fixed from
B_0 before n,h. All fields/operators in these comparisons are actual.

The same source path, rows, roots, modes, full load/Gram/background,
circular routes and final output are retained. A stricter one-time
initial selection pays total source/physical error <=s^2 ell eta/1024,
relative to the endpoint factor 1/16. The actual receiving angle is
>=7eta/8. No already qualified R30 or N56 member is updated or replaced.

The new C_ord uses actual complete inner/outer inverse and field
bounds, reach, marked fluid-channel clearance, gap, actual residual
and response angle, and explicit next-use reserves. Its constants
are declared from the source data and full cost recurrences before
qualification. It contains independent complete ordinary controls.
It does not use a phase inverse, divide by q_D, or request zero
charts that N56 did not prove. HP4--HP7 prove this receiver's control
statement instead of applying ac6 with missing hypotheses.

At the literal source endpoint, the ordinary outer rule has the
complete ac6 forward prices and a zero inner perturbation. Its
actual first output passes the SAME C_ord tests, with new angle
>=35eta/68>eta/2. For q=sqrt(1-eta^2/256)<1, the combined original-e
estimate is

 max_path e <= (107/85)e_0,
 e_final <= q (7/85)e_0.

The full source costs remain charged. Receiver costs add the actual
normal-chart/field/normal/area/regraph costs C_j|a_R|, with complete
pair inverse max(K_I,K_B). The large inner inverse is not inserted
into an outer-only perturbation price; it is fully charged whenever
inner motion is used.

This is a genuine receiving state beyond the source implementation:
the first outer output has a nonzero half-turn-odd height and hence
is not any old affine target. From the receiver input and output,
a separately priced positive complete inner normal motion remains
in C_ord and creates material above the top of every old affine
housing. Its positive size can depend on the fixed h; it does not
alter the earlier travel T.

No renewed iteration is proved. The first unpaid estimate toward
the exact endpoint remains affordable relative control of the
whole evolving finite-h residual, with nonstalling descent,
summable all-order geometry and positive limiting channels.
The fixed absolute source tolerance does not supply that estimate.

Route worth continuing: YES for independent whole review of this
finite interface; NO for relabeling its fixed-profile first return
as residual renewal. The recommended next step is to review HP2's
eta-relative chart/response transfer, HP4's independent full-inner
caps and HP7's paid ordinary freedoms. No automatic gate or
successor is started.

<!-- END RESULT.md -->

<!-- BEGIN COST_LEDGER.md -->
# N57 complete cost ledger

The full 199-line source ledger is reproduced verbatim inside P.md
and retained as sources/N56_COST.frozen.md. Its original constraints
remain and H6 strengthens two error thresholds. This file records
the additional receiving costs and their relation to the source.

| Stage | Complete physical costs | Selection and scope |
|---|---|---|
| Initial continuum | Actual B_t inverse, original load/full spherical DtN, uniform factorial collar, W_t, sealed C_t inverse, physical-area kernels, three columns, passive derivative and L_t | Before n,h; no transported old W |
| Profile/chart | Actual initial q_B0 profile f, complete outer chart and full inverse; C_mix,M,L_resp; affine normal graph b_A(t) with all A_j; coordinate transition | Before n,h; T chosen at eta precision once |
| Source rows/routes | Every finite row and perturbation, fixed feedback, full real A and Gram/load, whole-interval direction avoidance, fixed Q, six controls, normal-ended routes and ACTUAL lengths | After n, before h; no fictitious circular transport |
| Literal physical source | r_p=ell_p h(1+h beta_p), h^2/100 rounding, every mouth, full moment/complement problem, same-six-root derivatives and actual third coefficient | One positive h; accepted428 on one supplied path only |
| Source full geometry | B_j recurrence for ambient/inverse flow, all root/moment/normal/area derivatives and finite regraphs; reach r_s and actual radii ell_min h/(2k) | May be very large in n,h; all remain charged |
| Source full forward | M_full=C_data[1+2/(k g_* theta_h^2)], entire weak space; actual field/conormal at every finite order | No sealed inverse substituted for physical inverse |
| Reference conversion | H1 pullback and inverse <=B_1^3; complete pulled inverse <=B_1^6 M_full=K_s; K_I=4K_s; C6 cap G_6=4B_6 | Known upper recurrences, independent of favorable outputs |
| Ordinary outer call | Actual two-derivative weak formulas, fixed observer C_obs, M a_R^2 remainder, L_resp a_R response change; C_B,j a_R geometry and C'_B,j a_R field costs | Price is independent of inner motion because it is exactly zero |
| Optional full-inner call | Complete M_E, Neumann coefficient test, C_Efor=(4/3)C_Eobs M_E^2 c_E T_1||ell_p,E||, H4 and q costs with actual collars, every C_E,j z and regraphs | At the SAME positive h; z may be tiny; its residual maximum <=(1+mu/16)e is separately charged |

Let S0=s^2 ell, alpha=a_def(lambda)>=1/16. H6 gives
source error <=S0 eta/2048 and physical error <=S0 eta/2048.
The total <=S0 eta/1024 is <=alpha S0 eta/64.
The additional continuum direction error is <=alpha S0 eta/64.
Thus the normalized source residual direction error is <=eta/32.
The actual transported outer response error is <=eta/64 in units
of v_0. This is the receiving precision that ell/4 would not pay
when eta is small.

The old N56 weaker source/physical bounds still hold, so
max_source e<=107e_0/85, end_source e<=7e_0/85 and
min_source e>=11e_0/257. There is no reset of e_0.
The ordinary receiving step has max e equal to its actual input
e_1 and end <=q e_1, q=sqrt(1-eta^2/256).
Both its source input and first ordinary output pass the same
next-use tests. Hence max_combined e<=107e_0/85 and
end_combined e<=q(7/85)e_0.

The actual source gap is >=delta. The ordinary gap is
>delta-delta/1024>15delta/16. The complete inner body,
its radius/reach and every physical source root are unchanged
on the receiver segment. Its complete pair inverse is still
max(K_I,K_B), even though its perturbation is 0 plus Delta A_B.

Complete normals and physical areas always use
nu composed with Psi=D Psi^{-T}nu_ref/|D Psi^{-T}nu_ref| and
dS composed with Psi=det(D Psi)|D Psi^{-T}nu_ref|dS_ref.
The scalar conormal uses the different identity
q composed with Psi=|D Psi^{-T}nu_ref| partial_nu_ref(U composed
with Psi). Neither transport factor is suppressed.

Composition and inverse costs for the concatenated path are the
finite partition/product polynomials in source B_i, affine chart
A_i and receiver C_B,i|a_R|. Source regraphs plus the priced chart
transition and ordinary normal regraphs are included. Only the
fixed common master X/Y_plus is used. No new deep continuation,
new h, new cavity or new source representation is requested by
the receiver.

All higher-order costs form one statement for every fixed j.
There is no uniformity as j tends to infinity and no infinitely
many smallness conditions on the selected n,h. There is also no
claim that these finite costs can be summed over infinitely many
later calls.

<!-- END COST_LEDGER.md -->

<!-- BEGIN CLASS_SCOPE.md -->
# N57 class and next-use scope

The geometric envelope G, ordinary eligible class C_ord, finite
source implementation and executed two-stage curve are distinct.

G contains independent complete ambient images of D_ref and B_0
with legal strictly nested geometry and positive physical scales.
The inner map is not the outer map applied to a different surface.
No retained housing or source equation defines this envelope.

C_ord is the independent five-test class in S part B:
actual full inverse/field/conormal upper bounds, map and
reach/channel bounds, gap/legal geometry, actual residual and
actual transported-response angle, and next-use reserves.
The constants are taken from declared a priori formulas on the
initial supplied data and one positive h before qualification.
They are not the set of outputs and are not an assertion that
every state admits some unknown favorable controller.

The source implementation is the specific affine B_t/C_t,
three-column finite real rows, calibrated circular routes
and six-root family reproduced in S part A and SP1--SP8.
It remains subject to its thin analytic-housing exclusion.
That exclusion is not asserted for G or C_ord.

The executed curve first follows this EXACT source family,
then freezes its actual D_1 and applies the deterministic
ordinary real outer rule to the actual B_T. No source seed,
field, root, gap or h is reset at this transition. No source
representation is used by that ordinary rule.

The ordinary receiver is newly proved. It is not ac6's
eligible class with its q_D zero-chart test silently omitted.
Accepted ac6 supplies the actual profile construction and
generic complete outer forward bounds. HP4 supplies an
ordinary-only inner field/inverse class and HP5--HP7 prove
the entire control and freedom statement using its actual
hypotheses. Ordinary controls never divide by q_D, and
every conormal condition they use is proved explicitly.

The actual source endpoint and the first ordinary output
both satisfy the same C_ord tests, including the actual
new q_B response and reserves for its next call. In fact
the selected source curve lies in that independent class,
as a derived qualification result. No assertion is made
that every C_ord input, or every subsequent output,
returns to C_ord.

Full-wall freedoms are priced, not decorative. HP7 proves
positive C_ord intervals for prescribed complete ordinary
inner or outer velocities with their actual full inverse
costs. The entire-inner outward motion creates material
above x3=a-delta, outside EVERY affine source housing.
The first ordinary outer output has a nonzero J-odd graph
part and thus is outside the whole affine-target family.
These are qualified accessible states. The small inner
release does not establish escape from every possible
nonzero-field region or a macroscopic continuation corridor.

No further phase application is promised: output q_D zeros,
phase divisibility, protected phase channels or a phase inverse
would need new proofs if invoked later. No deep continuation
of the new ordinary B is inferred from the source collar.

This finite handoff does not claim H-renewal, uniform
invariance, nonstalling descent, a summable all-order
budget, a legal infinite limit or an exact CB pair.
Accepted first H ac6 retains its own scope and credit.

<!-- END CLASS_SCOPE.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->
{
  "status": "AUTHOR_UNVERIFIED",
  "round": "N57",
  "single_joint_initial_member": true,
  "frozen_previous_instances_modified": false,
  "selection_order": [
    {
      "stage": 1,
      "objects": "Original k,d, unit plane, master X/Y_plus, B0, K0 and three moments; complete actual affine-family inverse and factorial collar",
      "before": "delta, T, n, h and any physical success"
    },
    {
      "stage": 2,
      "objects": "Prospective theta_* and fixed nonzero global J-odd real polynomial f from actual q_B0/Poisson response",
      "input": "accepted ac6 S3-S6 at its small-gap scope",
      "before": "delta, final T, n, h"
    },
    {
      "stage": 3,
      "objects": "One compatible initial delta; housing and actual L0; ell,v0,eta>0; complete outer chart r_B,K_B,H_B,Q_B,M,L_resp,C_mix and e_*",
      "restrictions": "delta<=epsilon_*/16, delta<=1/(4k), original phase/rank conditions and positive pairing",
      "before": "final T,n,h"
    },
    {
      "stage": 4,
      "objects": "One positive T and its honest affine normal chart b_A(t)",
      "restrictions": "all N56 continuum conditions; ||b_A||C6<=r_B/32, ||L_t-L0||X<=eta ell/64, ||V[b_A]-V0||Y_plus<=eta v0/64",
      "before": "n,h",
      "later_reduction_allowed": false
    },
    {
      "stage": 5,
      "objects": "The fixed one-path source t(lambda),a_def(lambda); continuum C_R; one finite n divisible by four",
      "restrictions": "C_R s<=ell eta/2048, s^2 ell<=e_*/8 and every original finite-source condition"
    },
    {
      "stage": 6,
      "objects": "Constant real rows, original feedback, protected Q and six controls, whole-interval normal-ended routes, actual lengths, defining functions and top exposure mark",
      "restrictions": "all accepted428 I1-I6 inputs and literal initial affc binding",
      "before": "h"
    },
    {
      "stage": 7,
      "objects": "One positive h_* and the same-six-root physical source family",
      "restrictions": "all accepted428/affc thresholds, E_plus(h_*)<=s^2 ell eta/2048, top exposed patch and small-mouth requirements",
      "later_reselection_allowed": false
    },
    {
      "stage": 8,
      "objects": "A priori source cost bounds B_j,M_full,r_s,c_ref,c_s; receiver inner caps G_6,K_I,H_I,Q_I; independent G and C_ord",
      "restrictions": "defined from source-data cost recurrences and complete forward estimates, before qualification; no favorable-output predicate"
    },
    {
      "stage": 9,
      "objects": "Actual source qualification, exact endpoint handoff, deterministic ordinary outer amplitude and first output qualification",
      "restrictions": "no n,h,delta,T,source row or root replacement"
    },
    {
      "stage": 10,
      "objects": "Optional available complete inner/outer ordinary velocities and their positive local parameters",
      "restrictions": "full inverse and all geometric/field slacks charged at the same h; these local parameters are not the affine T"
    }
  ],
  "angle_bounds": {
    "source_all_states": "theta >= 959 eta/1089 > 7 eta/8",
    "first_receiver_output": "theta_plus >= 35 eta/68 > eta/2 > mu",
    "mu": "eta/8",
    "q": "sqrt(1-eta^2/256)"
  },
  "original_residual_bounds": {
    "source_max": "107/85",
    "source_end": "7/85",
    "source_positive_floor": "11/257",
    "combined_max": "107/85",
    "combined_end": "(7/85)*sqrt(1-eta^2/256)"
  },
  "outer_price_depends_on_inner_inverse": false,
  "inner_inverse_is_retained_in_pair_and_inner_motion": true,
  "phase_zero_hypothesis_used_by_receiver": false,
  "normalized_C0_transfer_differentiated": false,
  "universal_invariance_or_renewal": false,
  "fact_submit_count": 0,
  "mathematical_computation_count": 0,
  "new_actor_count": 0,
  "automatic_successor": false
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN CORRECTION_LEDGER.md -->
# N57 source and scope corrections

All items are part of this complete AUTHOR candidate. They do not
alter the frozen N56/N55/N54 or accepted R30 bytes.

1. The N56 output remains literal. The new member is jointly selected
   initially; no existing qualified h, source, gap or root is changed.
   The full N56 definitions/proof/cost ledger are embedded internally.
   Its author finding and the two reviews are not predecessors.
2. The initial global profile is selected from the actual B0 field
   by the accepted ac6 small-gap mechanism. The new delta also
   satisfies N56's independently proved full collar constraints.
   A finalized accepted R30 physical seed is not substituted.
3. The old ell/4 continuum variation is insufficient for an unknown
   small eta. H5 strengthens it to eta ell/64 and pays the actual
   transported V variation at eta v0/64, on an honest fixed outer
   normal chart. T is selected once before n,h.
4. Both source and physical errors are selected relative to the
   receiving endpoint alpha=1/16 and eta, each <=S0 eta/2048.
   Their normalized endpoint contribution is <=eta/64. No
   derivative is inferred from accepted428's C0 transfer.
5. The receiver is a NEW independently defined ordinary-only class.
   ac6's complete input class is not invoked with its q-zero
   predicate removed. HP4 proves the new complete inner class,
   HP5 its controller/reentry and HP7 its ordinary freedoms.
6. The entire inner inverse is retained as M_full and then converted
   to the fixed reference norm by the paid B_1^6 factor. Its cap,
   physical conormal/field upper bounds, complete reach and marked
   channel clearance are defined before qualification. The norm
   conversion is not silently omitted.
7. Uniform H4 constants for the bounded C6 map/inverse cap are
   justified using ellipticity >=(1+G_6)^-5, coefficient derivative
   bounds, tangential difference quotients and normal recovery.
   The new proof does not infer a large-map inverse from 9c's
   small-map continuity theorem.
8. The outer inverse/strong-field caps are enlarged by factor two
   for genuine strict slack. Its response price remains the proved
   outer-only price. No fictitious inner perturbation is charged
   to M,L_resp; any actual inner motion pays its full cost separately.
9. Every source state is shown to pass C_ord; this fact is proved
   after the tests are declared. The class is not defined by
   those states or by a desired successful output.
10. The receiving output angle is recomputed using the actual new
    V, with DeltaV and the nonlinear error both charged. The same
    complete next-use reserves are checked at the actual output.
11. A top housing patch is protected by an additional INITIAL
    small-h condition. A paid complete inner normal displacement
    then violates the x3<a-delta bound shared by ALL old affine
    housings. This establishes more than an unused coordinate.
12. The ordinary first outer output has a nonzero J-odd graph part,
    whereas every affine source target is J-even. It is therefore
    an actual qualified output beyond that source representation.
13. Finite handoff/first ordinary reuse is the stated conclusion.
    Renewal of the whole finite-h residual and summable infinite
    geometry remain unpaid. The extra available inner release
    is not silently included in the executed H10 net bound.

Documentary repairs: the first assembly command had one incorrect
relative path for TASK.md; it failed to read any file there and was
corrected to the worker's own TASK.md. The first frozen-manifest
check was run from the wrong working directory; all paths failed
to open. Re-running in the declared N56 packet directory passed
all 28 entries. Neither error changed a frozen artifact.

<!-- END CORRECTION_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->
# N57 self-audit

This is an author check, not native verification or independent review.

- Original plane and incidence: fixed coefficient-one p, fixed k,d.
- Observation: unchanged complete X/Y_plus and full complex FF4;
  no wall-mode/angular truncation or smaller norm.
- Actual source: every source/correction step of N56 is internal,
  including actual W_t, full Gram/load, passive scalar, third mode,
  circular routes, full cells, same six roots and background.
- Initial identity: the source start is the same jointly selected
  affc tau=0 body. Its output is carried literally to the receiver.
- Parameter order: profile, collar, delta, outer price and T precede
  n,h; eta precision is explicit. Positive T is never reduced after h.
- Inner price: complete M_full and H1 reference conversion included.
  Caps follow from prequalification data/recurrences, not output
  success. Actual inner movement uses that large inverse.
- Outer price: a full normal-height neighborhood and actual
  transported response; no frozen V0 at the endpoint.
- Controller: source geometry and ordinary eligibility are separate.
  New C_ord is proved directly; no missing ac6 predicate is waived.
- Conormals: only actual upper bounds are used in the ordinary
  branch. No output phase zero, division or q-image chart is asserted.
- Algebra: source angle >=959eta/1089>7eta/8;
  ordinary updated angle >=35eta/68>eta/2>eta/8.
  The second-order norm square retains cross and square errors.
- Next use: same five C_ord tests pass at the source endpoint and
  first recipient output, with actual new q_B,V, gap and reserves.
- Geometry: complete connectivity, positive radii/reach/clearance,
  all mouth and cavity walls, normals, physical area, flows, inverse
  maps and finite regraphs remain accounted for.
- Independent controls: positive priced intervals exist for complete
  ordinary inner/outer velocities; the stated inner release is
  actually eligible and crosses every old affine housing's height cap.
- Nonconfinement scope: actual ordinary outer output leaves the
  affine target family. No global absence of an exclusion or exact
  root in the receiver guard is asserted.
- Scope: finite handoff plus first ordinary reuse only. No evolving
  target renewal, universal return, nonstalling, summable tail or
  exact CB pair.
- Upstream status: both final N56 reviews read and report no gap
  at their declared scopes; their advice does not change author status.
- Native inputs: five fresh accepted fact strings archived; N56's
  four old source copies match them up to one terminal LF.
- Gate: no fact_submit. No mathematical computation, new actor,
  external write, Goal/model/account action or automatic successor.
- Integrity: final publication/readback/report hashes are separately
  recorded after text assembly. These are not mathematical verification.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_READINGS.md -->
# N57 source/read ledger

Reading, retrieval, copying and hashing are distinct below. This
round produces an AUTHOR candidate only, with no native gate.

## Assignment, current direction and memory

- TASK.md: complete at start; complete current copy archived at
  assembly. Its one bounded N57, no-gate, no-new-actor, no-mathcompute,
  preserve-frozen-bytes and no-successor limits control this packet.
- Own local_memory notes/events: the last four notes and last five
  events were read, including the N53--N56 terminal records. A larger
  first display was truncated and is not a whole-history read.
- query-memory, direct-proving and search-math-results skill files
  were read and their use announced. No parallel agent was created.
- Current expert_guidance/GUIDANCE.md opening 1--100 and both
  do-not-cite sections were read. Only the current controlling
  opening and citation restrictions were used; no whole historical
  guidance read is claimed.
- The exact pinned PHAROS_LONG_TERM_TASK.md lines 50--210 were read,
  including all of sections 3--5. The complete shared INTERFACE.md
  was read. These are scope contracts, not correctness inputs.
- Main GM c5ce64b6904a6ce5, 6692acda0ea4ec97 and
  9e12d560f69531c4 were fetched and read in full. They identify
  accepted first H, N56's finite scope and the remaining renewal
  problem. No main assessment is used as a mathematical predecessor.
- Fact search preceded the proof. Its targeted results included
  428d11a65fe08077 and the established physical source/response
  facts. Search output containing unrelated long historical
  statements was not treated as a whole mathematical read.
- Plan ab3150cdfefa7a4b records this finite handoff route before
  the consumer was assembled.

## N56 source and required reviews

Own frozen N56 S.md and RESULT.md were read completely. Its P.md
was read completely in ranges 1--239, 240--485 and 486--624.
Its complete COST_LEDGER.md was read; the small span lost in an
early combined display was reread as lines 82--112. Its
SOURCE_READINGS.md was read completely for provenance. The
frozen S/P/cost bytes are copied exactly into sources/; the source
definitions, complete proof and cost ledger are reproduced inside
this consumer. Its only strengthened selections are explicitly
listed in CORRECTION_LEDGER.md.

The exact activation N56_CORRELATED_SOURCE_FINAL_WHOLE_ADVICE.md
was read completely, with lines 100--146 reread after an early
combined display truncated its final binding table. It reports
no substantive gap at the finite declared scope. Its exact final
S/P/cost hashes match our frozen source copies.

N56_P1_PARAMETER_APPLICATION_ADVICE.md was initially unavailable
at the task's named activation path. It appeared during this round
and was then read completely, all 79 lines. It finds the common
collar/all-finite-parameter-order application paid by the complex
inverse, uniform factorial estimates, Cauchy coefficient lift and
Taylor gluing. No provisional finite-J objection is retained.
This is an application review, not acceptance of the whole N56.

The complete AFTER_FIRST_H_ARCHITECTURE_ADVICE.md was read from
the exact public path named by main GM9e12. It identifies evolving
finite-h residual renewal as the subsequent problem. The old
N56 archived CLASS_SCOPE_ADVICE.md was also read completely for
the distinction between an envelope, eligible inputs and a curve.
All these reviews are ADVICE_ONLY; none is a predecessor.

## Accepted native inputs

Fresh fact_get(with_proof=true) returns for all five inputs are
archived in sources/NATIVE_STRINGS.json. SOURCE_BINDINGS.json
records exact native hashes and compares the four older N56
source copies: all statement/proof pairs agree after allowing
exactly one terminal LF. Native membership, not historical
AUTHOR wording inside some accepted statements, determines status.

| Native fact | Actual substantive reading this round | Use |
|---|---|---|
| ac6edaca56e3ddfa | Complete statement; proof section 4 (302--358), complete 5--7 (359--708), and 9.1 plus most of 9.2 (834--960, overlapping redisplay 875--960) | Actual pre-n/h global profile/small-gap coupling; complete independent outer chart, inverse, M/L/mixed prices, actual normals/areas, damping and local inner-price technique |
| affc6ad13adab66d | Complete statement from the now freshly bound own copy | Permitted initial source, phase point and nonzero L, real-row predicates and exact initial physical conventions |
| be009316fe50f7a8 | Complete statement from freshly bound own copy | Original torus/cavity/three moments/six controls, complete initial source and route conventions |
| 428d11a65fe08077 | Complete statement; proof 589--620 including (6.8); the source consumer's complete input checks and cost recurrences are read inside N56 | ONE supplied-path normalized C0 transfer, physical full inverse, costs and exact initial binding; no parameter derivative inferred |
| 9c6765dbbdd8695f | Statement 61--106; proof II.1,872--1005 | Complete unchanged-load fixed-space formulation and actual conormal pullback/regularity mechanism; large-map uniform coefficient estimate is justified internally in HP4 |

The remaining native proofs were retrieved but not freshly
re-audited in full. No such reading credit is claimed. They are
used as accepted facts only at the explicit scopes above.

## Primary factorial source

Costabel, Dauge, Nicaise, Corner Singularities and Analytic
Regularity for Linear Elliptic Systems, Part I: Smooth domains,
February 2010 preliminary author version. The existing exact
downloads/CoDaNi_Analytic_Part_I.txt was reused without
re-extraction. This round read:

- 3880--3988, the local parametrix perturbation and Corollary 2.2.16;
- 4095--4145, the admissible boundary system definitions;
- 4350--4438, the tangent ellipticity/covering definitions;
- 4690--4760, basic nested estimate (2.47) and regularity context;
- 5200--5305, Proposition 2.6.4's normal-derivative induction;
- 5420--5625, Remark 2.6.8 and Theorem 2.7.1 with its proof.

The original public PDF URL was opened through web:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf
but the fetch timed out. The local exact primary text supplied
the actual reading. No new arXiv version or journal identity is
asserted; this is the explicitly identified 2010 version.
The previous N56 Matlas searches returned unrelated results;
none is used. No new external machinery beyond this already
identified primary estimate is imported. SP1 states its complete
homogeneous Dirichlet specialization and checks its definitions,
coefficient bounds, complex-parameter absorption, normal
derivatives, Taylor identification and uniform applicability.

## Integrity and operational scope

Frozen N56's 28-entry manifest passed in its declared packet
directory. The earlier wrong-directory attempt opened no files
and is not an integrity verdict. N55/N54 checks and final
publication/report readbacks are recorded in the final binding.
R30 was read only through its accepted native return and copied
locally; no other worker private files or frozen R30 files were
opened or edited.

The first documentary assembly used an incorrect relative
TASK.md path and failed before reading any content there.
It was corrected to the worker's own TASK.md. All substantive
reading and writing stayed in this worker home or the exact
shared task/guidance/advice/fact resources.

No mathematical computation was run. Node scripts only assemble
text, compare source strings, compute documentary hashes and
write/read the required reports. No fact_submit, new actor,
Goal/model/account action, outward write or successor was used.
Final whole GM retrieval is an exact string readback of the
complete evidence, not an independent proof verification.

<!-- END SOURCE_READINGS.md -->

<!-- BEGIN SOURCE_BINDINGS.json -->
{
  "created_utc": "2026-10-23T10:06:35.468Z",
  "native_sources": {
    "ac6edaca56e3ddfa": {
      "predecessors": [
        "affc6ad13adab66d",
        "be009316fe50f7a8",
        "9c6765dbbdd8695f",
        "edce6d1507222d53",
        "9777c4cd61c4e2fd",
        "f0504a2b98a31670",
        "5b96de983e82c56b",
        "c9b870abbc056ca4",
        "536348d713ad1b11"
      ],
      "statement_sha256": "06ff63764bc2462712ab1e96b7eaee9044199902ba23bebb8b100a21ae5c13d6",
      "proof_sha256": "28833ee95e6c47bc682feb4ab2f646a9d8a8a7c641148310f462ba534d3a99a2"
    },
    "affc6ad13adab66d": {
      "predecessors": [
        "be009316fe50f7a8",
        "0344a2af43a272ae",
        "9c6765dbbdd8695f"
      ],
      "statement_sha256": "c7ec867b9a8d077aafca399e1a70177db2b4942e4468dcba1ab7f6f288cbbae6",
      "proof_sha256": "696f4e008f3f61faf9d0354efc7f466407a83d27451d22c34a09c1ac93604745",
      "statement_matches_prior_copy_exact": false,
      "statement_matches_prior_copy_one_terminal_lf": true,
      "proof_matches_prior_copy_exact": false,
      "proof_matches_prior_copy_one_terminal_lf": true
    },
    "be009316fe50f7a8": {
      "predecessors": [
        "edce6d1507222d53",
        "c9b870abbc056ca4",
        "536348d713ad1b11",
        "c20a00c4648e849b"
      ],
      "statement_sha256": "791ff7f58190835835b3c602a951c377f984f307c790a965dd636140486ae7ab",
      "proof_sha256": "c41dc38dbf487d0c59717c11f0abfff3d0f1faec17aeb93086f20b8e860eaafb",
      "statement_matches_prior_copy_exact": false,
      "statement_matches_prior_copy_one_terminal_lf": true,
      "proof_matches_prior_copy_exact": false,
      "proof_matches_prior_copy_one_terminal_lf": true
    },
    "9c6765dbbdd8695f": {
      "predecessors": [
        "2c98210dc59fde04",
        "edce6d1507222d53",
        "e069ec44db95bf21"
      ],
      "statement_sha256": "44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b",
      "proof_sha256": "97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8",
      "statement_matches_prior_copy_exact": false,
      "statement_matches_prior_copy_one_terminal_lf": true,
      "proof_matches_prior_copy_exact": false,
      "proof_matches_prior_copy_one_terminal_lf": true
    },
    "428d11a65fe08077": {
      "predecessors": [
        "be009316fe50f7a8",
        "affc6ad13adab66d",
        "edce6d1507222d53"
      ],
      "statement_sha256": "7e4af8f44f67fa6e374d7387dce97b9df0ff25de1d6e8deb4007c40e1acb7959",
      "proof_sha256": "084ee043b1aeb6e4eadfd6b31e90302bc275099f84cba26b79294618c96ffc09",
      "statement_matches_prior_copy_exact": false,
      "statement_matches_prior_copy_one_terminal_lf": true,
      "proof_matches_prior_copy_exact": false,
      "proof_matches_prior_copy_one_terminal_lf": true
    }
  },
  "frozen_source_copies": {
    "S.md": {
      "sha256": "838f61f58149adf4db4835a6a81c0a0fc2dd09859e2f64aa70c4cc31b9d59077",
      "bytes": 11227,
      "exact": true
    },
    "P.md": {
      "sha256": "2d31ae387987a2e1b6fee4dc00672f6fc0c1635fda25852cc760bb589d25a24d",
      "bytes": 36102,
      "exact": true
    },
    "COST_LEDGER.md": {
      "sha256": "ddeffdb65416317343eab74b2bd99f43669e7458fbd01376d635c1b66fb82042",
      "bytes": 10909,
      "exact": true
    }
  }
}

<!-- END SOURCE_BINDINGS.json -->

<!-- BEGIN EXTERNAL_REFS.json -->
[
  {
    "key": "CDN2010Smooth",
    "authors": ["Martin Costabel", "Monique Dauge", "Serge Nicaise"],
    "title": "Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains",
    "year": 2010,
    "version": "February 2010 preliminary author version",
    "url": "https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf",
    "cited_for": "Theorem 2.7.1(i), Remark 2.6.8 and Proposition 2.6.4: local factorial boundary estimates with full normal derivatives and controlled dependencies, applied and expanded in internal SP1",
    "arxiv": null,
    "reading_source": "downloads/CoDaNi_Analytic_Part_I.txt",
    "scope": "No native submission authorized; metadata preserved for any later whole consumer review."
  }
]

<!-- END EXTERNAL_REFS.json -->

<!-- BEGIN READ_SNAPSHOT_BINDINGS.json -->
{
  "created_utc": "2026-10-23T10:06:35.547Z",
  "snapshots": [
    {
      "name": "N56_FINAL_WHOLE_ADVICE.md",
      "source": "activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/N56_CORRELATED_SOURCE_FINAL_WHOLE_ADVICE.md",
      "sha256": "31ca9fa26800592fc11dabecaa68d1dd617b0f00f62a28b0f90bca62c30b63de",
      "bytes": 24287
    },
    {
      "name": "N56_P1_APPLICATION_ADVICE.md",
      "source": "activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/N56_P1_PARAMETER_APPLICATION_ADVICE.md",
      "sha256": "9638282c2ed400dfcbd22e38ace19189b6ac85c36350714f618dd7d322c140f9",
      "bytes": 11967
    },
    {
      "name": "AFTER_FIRST_H_ARCHITECTURE_ADVICE.md",
      "source": "subagents/sub70/AFTER_FIRST_H_ARCHITECTURE_ADVICE.md",
      "sha256": "3fe7aea8086b991b4d00f8dba84ce5e50eb372df5ee0a61d5904c476a61b5931",
      "bytes": 14637
    },
    {
      "name": "INTERFACE.md",
      "source": "activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md",
      "sha256": "10ef3f80d24c4e39fd4021c3db5da07d2a8b6e53aeaaa210993d2fa8d5b08971",
      "bytes": 10322
    },
    {
      "name": "PINNED_TASK.md",
      "source": "materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md",
      "sha256": "d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5",
      "bytes": 21561
    },
    {
      "name": "GUIDANCE_EXCERPT.md",
      "source": "expert_guidance/GUIDANCE.md, lines 1--100 and 376--385",
      "sha256": "979f7f9a2259a77f223adc2b26e8cb657aa1fff3a7f2a411502117c31041aaa8"
    }
  ],
  "scope": "Copy/hash does not imply whole substantive reading; see SOURCE_READINGS.md.",
  "primary_text": {
    "source": "downloads/CoDaNi_Analytic_Part_I.txt",
    "sha256": "6fabd500ec077fde65bed97205d8ce69dd20e081b5bbc8f5fcdb7bf9ccd6088e",
    "bytes": 635502
  }
}

<!-- END READ_SNAPSHOT_BINDINGS.json -->
