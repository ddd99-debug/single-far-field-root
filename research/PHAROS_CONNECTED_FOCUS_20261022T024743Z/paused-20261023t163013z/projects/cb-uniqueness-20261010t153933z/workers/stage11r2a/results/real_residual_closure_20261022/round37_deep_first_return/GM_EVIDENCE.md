# stage11r2a R37 whole deep first ordinary return

execution_backend: PHAROS. AUTHOR_UNVERIFIED; fact_id=null.
One complete consumer. No gate, fragment submission, actor, computation or Goal.
Plan GM8905bd4ed46b3636. Every new step is internal to this whole proof.

===== BEGIN S.md =====

# R37 — Actual first ordinary return for one new deep design

execution_backend: PHAROS. Worker stage11r2a. AUTHOR_UNVERIFIED.
One complete consumer; fact_id=null. No fact_submit, gate or successor is authorized.
The new proof is internal to P.md. R7 is a source of the question, never a predecessor.

## Physical objects and the fixed deep selection

Fix k>0 and d in S² before the geometry, choose e3=d and retain only
p(x)=exp(ikx3) with coefficient one. A legal CB material is a nonempty
bounded path-connected open subset of R³ with compact connected embedded
one-sided C∞ complete boundary and connected own exterior. U_E=p+s_E
is its actual complete sound-soft field. Material normals point into
fluid. FF4 means s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).
A superscript ∞ means the ordinary far field F/(4π).

Set R0=32/k, a0=8/k, b*=237/(50k),
C_b={x:(sqrt(x1²+x2²)-R0)²+x3²<b²}, B=C_a0, Σ=∂B,
Y_b(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J_b(θ)=b(R0+b cosθ), I_deep=[3799/(800k),3801/(800k)].
W is the stationary complete continuation from fact b0d83d237e1e7fff
on G_C_b*. Write P_b for the complete exterior Dirichlet operator
on C_b, P_b,y for its PHYSICAL-AREA kernel, q_b=∂ν U_C_b,
g_b=W|∂C_b and T_b=P_b g_b=W-U_C_b.

The unchanged observations are
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
Yplus=H²({46/k<|x|<54/k};C)⊕H²(S²;C).
The second component is the COMPLETE complex FF4. Each Cartesian
volume multiindex through order two is counted once; the sphere uses
the function and covariant derivatives through order two and area 4π.
The real inner product is Re of the Hermitian inner product,
conjugate-linear in its first entry. Obs denotes these observations.
All geometry and motion is supported inside 44/k; the full weak
sphere is 45/k.

Keep exactly the prospective θ* and nonzero real finite Fourier
polynomial f0 of accepted ac6edaca56e3ddfa. It is odd under
J=diag(-1,-1,1). Its actual response is
V0=Obs P_B(q_B f0), q_B=∂ν U_B, v=||V0||_X>0.
Put θbar=θ*+π, y_b=Y_b(θbar,π), c0=(1,i,0)^t,
a_b=(Re g_b,Im g_b,cosφ), H_b^0=P_b a_b,
F_b^0=(H_b^0)^∞, G_b^0=(F_b^0)*F_b^0,
E_b=||F_b^0 c0||². For a real-source column map H define
bload(H)=4πH∞(-d), G(H)=(H∞)*H∞ and
ρ(H)=-Im(c0* bload(H))/(k||H∞c0||²), when defined.

Define the full point-row direction and passive leading source by
D_b=J_b(θbar)P_b,y_b a_b(θbar,π)^t,
N_b=-Im(c0* bload(D_b))-2k Re〈F_b^0 c0,D_b∞c0〉,
L_b=D_b c0+[N_b/(kE_b)]T_b.                              (D1)
Define
Φ(b)=(Obs[kE_b D_b c0+N_b T_b],V0)_R,                    (D2)
Jphase(b)=Im(conj(g_b(Y_b(θ*,0)))∂θg_b(Y_b(θ*,0))),
Kphase(b)=|g_b(y_b)|²,
Z={b in I_deep: Φ(b)Jphase(b)Kphase(b)=0}.               (D3)

P1–P3 rebuild the radius argument: these functions are real analytic
on (b*,a0), their product is not identically zero, and Z is finite.
Fix the selected R7 radius b in int(I_deep)\Z ONCE. No further
condition on b, radius refinement or numerical identification is
introduced below. The statement applies to every such selected b.
Set δ=a0-b, L=Obs L_b, ell=||L||_X,
f=sign(Φ(b))f0, V=Obs P_B(q_B f),
η=|Φ(b)|/(kE_b ell v)>0.                               (D4)
Then G_b^0>0, ρ(H_b^0)=1, ell>0, 0<η≤1 and
(L,V)_R=η ell v.                                       (D5)
The exact real adjoint function, if needed, is
a_L(z)=J_b(θbar)Re[conj(g_b(y_b))q_B(z)
                         〈Obs P_b,y_b,Obs P_B,z〉_X]
       +[N_b/(kE_b)]Re[q_B(z)〈Obs T_b,Obs P_B,z〉_X].    (D6)
Its pairing with this f is positive; no range-density claim is made.

## One finite initial source and all its physical terms

For even n, s=2π/n, use the unchanged nodes
θ_i=θ*+(i+1/2)s, φ_j=(j+1/2)s, i,j=-n/2,...,n/2-1.
Start with rows s²J_b(θ_i)a_b(θ_i,φ_j). At
p0=(n/2-1,n/2-1) zero the row for coefficient bookkeeping, then
perturb the entire list by total size at most s^8 so all final
rows r_p are nonzero, have distinct directions and avoid ±e3.
In particular the p0 channel is present. Let H_n=ΣP_b,y_p r_p^t,
G_n=(H_n∞)*H_n∞, b_n=4πH_n∞(-d), ρ_n=ρ(H_n).
The full real symmetric matrix A_n is specified in P4 and satisfies
(A_n-ikG_n)ρ_n c0=b_n. For all sufficiently large n,
G_n≥g_n I, g_n=λ_min(G_b^0)/2, 3/4≤ρ_n≤5/4 and
Obs(T_b-ρ_n H_n c0)=s²L+Q_n,
||Q_n||_Yplus≤C_src s³.                               (D7)

Use the original degree-one cavity K0=B_(z1/k)(R0e1), where z1 is
the first positive zero of spherical j1. Its three eigenfunctions are
φ_j(R0e1+rω)=N j1(kr)sqrt(3/(4π))ω_j, j=1,2,3,
where N>0 makes them L²(K0)-orthonormal. Retain all three and
the six original real quadratic cavity controls. P5 constructs
normal-ended disjoint routes with their actual dimensionless lengths
ell_p and protects the two polar cavity caps and an exposed top
housing patch. With the full disk/half-space cell constant γ_cell
and disk ground parameter μ_cell from accepted428, set
β_p=μ_cell^-1 log(|r_p|/[γ_cell sqrt(3/(4π))ell_p³]),
r_p(h)=ell_p h(1+hβ_p), t_h=h³exp(-μ_cell/h).
Use the literal circular tubes, original smoothed minimum at h²/100
and the same six roots Re Z_h=t_h² A_n. The resulting actual D_n,h
is legal, contained in C_b, and has n² channels and genus n².
The constant-family application of fact428 is checked internally.
Its COMPLETE field, including the zero-moment background, all
three physical coefficients, original load and all Gram entries,
satisfies
R0=Obs(U_B-U_D_n,h), ||R0-s²L||_Yplus≤C_src s³+E_n(h),
E_n(h)→0 at fixed n.                                  (D8)
The complete inverse is at most
M_D=C_data[1+2/(k g_n t_h²)], channel radius is at least
ell_min h/(2k), and reach is at least r_s=c_geo h²/k.

Every constant for the outer rule below is fixed BEFORE n,h.
One initial n and then one strictly positive h*=h are chosen so
C_src s³≤η s²ell/32, E_n(h*)≤η s²ell/32,
(1+η/16)s²ell<e_*/8,                                 (D9)
as well as the finite geometric, Gram, six-root and cavity-chart
conditions in P5–P8. Thus the actual initial angle is at least
15η/17>7η/8. No parameter is changed after this qualification.

## The independent ordinary class

For an outer height β on Σ, use a fixed complete collar and
Ψ_B[β](y+rν0)=y+rν0+χ_B(r)β(y)ν0, B[β]=Ψ_B[β](B).
The collar is inside 41/k and fixed before n,h. The inner map is
independent; this outer map is not applied to the inner body.
Write
ν[β]∘Ψ_B=DΨ_B^-Tν0/|DΨ_B^-Tν0|,
f[β]∘Ψ_B=f(ν0·ν[β]∘Ψ_B),
V[β]=Obs P_B[β](q_B[β] f[β]).
Accepted ac6 §§5.1–5.4, with the sign of f reversed if necessary,
gives r_B,r_out>0, full outer inverse and complete collar caps
K_B,H_B,Q_B, and M,L_resp≥1 such that, on ||β||_C6≤r_B,
3v/4≤||V[β]||_X≤5v/4,
||R(D,B[β+af])-R(D,B[β])+aV[β]||_Yplus≤M a²,
||V[β+af]-V[β]||_Yplus≤L_resp|a|.                     (O1)
Caps K_B,H_B,Q_B are twice the proved bounds, for strict slack.
Higher fixed derivative bounds are finite and recorded. These
estimates use the complete outer inverse and original plane load.

Set F_j^+=max(1,||f||_Cj), v_-=v/2, v_+=2v,
τ=1/4, μ=η/8, C_*=max(1,M,L_resp), and
e_*=min{1,v_-²/(64τC_*),r_B v_-/(64F_6^+),
                              δ v_-/(64F_0^+)}.       (O2)
Here μ is an angle threshold, unrelated to μ_cell.

After n,h* are fixed, let D_ref=D_n,h*. Choose fixed reference atlas
bounds B_j≥1, dominating identity map/inverse and needed norm
conversions. Set K_s=B_1^6 M_D, K_I=4K_s, G_6=4B_6.
Choose compact core arcs through every physical fluid channel, with
short extensions into cavity and exterior, and let c_ref>0 be their
minimum distance from the complete material; set c_s=c_ref/B_1.
Fix nested complete fluid collars of ∂D_ref. Define H_I,Q_I as
twice the uniform H4 total-field and C1 scalar-conormal estimates
derived from G_6,K_I on these collars, increased by one.
P7 gives their finite coefficient, trace and chart recipes. They
are not selected from a residual or a future successful output.

The envelope consists of independent smooth ambient images of
(D_ref,B), identity outside 44/k, with strictly nested legal images
and finite derivatives/inverse derivatives of every fixed order.
The class C_ord has exactly the five ordinary tests of accepted4137,
instantiated at this new reference and δ:

1. ||β||_C6<r_B/4; full outer inverse ≤K_B, pulled H4 field ≤H_B,
   actual scalar conormal pullback C1 ≤Q_B. Higher fixed seminorms
   are finite.
2. D=Ψ_D(D_ref), sum of C6 displacement/inverse-displacement norms
   <G_6, full reference weak inverse <K_I, reach >r_s/2, every
   transported marked core clearance >c_s/2, pulled H4 field
   <H_I and C1 actual conormal <Q_I. All higher fixed seminorms
   are finite. The full cavity, channels and mouths are included.
3. gap=dist(∂B[β],closure D)>3δ/4, all geometry lies inside 44/k,
   and all original CB connectedness/embedding conditions hold.
4. For actual R=Obs(U_B[β]-U_D):
   0<e=||R||_X<e_*, v_-<||V[β]||_X<v_+,
   θ=(R,V[β])_R/(e||V[β]||_X)>μ.
5. ||β||_C6+2eF_6^+/v_-<r_B/2,
   gap-2eF_0^+/v_->δ/2,
   Mτe/v_-²<1/16 and L_resp τe/v_-²<1/16.

This is an independent open predicate, not the set of outputs.
C_ord does not divide by q_D or require transverse conormal zeros.
Nevertheless this specific design also has the actual cavity
q charts stated next; no exposed-housing q chart is claimed.

The ordinary rule at any input in C_ord is
a_R=τ(R,V[β])_R/||V[β]||_X²,
D(u)=D, B(u)=B[β+u a_R f], 0≤u≤1.                    (O3)

## Candidate finite first-return conclusion

For the one n,h* in (D9), both the actual initial pair (D_ref,B)
and its first output (D_ref,B[a_R f]) pass ALL FIVE identical
C_ord tests. Their actual angles obey
θ0≥15η/17>7η/8, θ1≥10θ0/17≥35η/68>η/2>μ.             (O4)
On the entire executed step,
||R(u)||_X²≤e0²-uτθ0²e0²,
max_u||R(u)||_X=e0,
47e0/64<e1≤q e0, q=sqrt(1-η²/256)<1.                 (O5)
The general C_ord input rule has the same one-step decrease with
θ in place of θ0; a universal return assertion is NOT made.

The executed gap is >15δ/16, the outer reach is ≥r_out,
the complete pair inverse is bounded by max(K_I,K_B), and every
inner channel, root, inverse and field remains literally unchanged.

Here are additional actual q charts, on the SAME D_ref. With
q_cav=Nk j1'(z1)<0 for the L²-normalized cavity modes, put
a_n=-q_cav ρ_n sqrt(3/(4π))>0 and
χ_±(z)=R0e1+(z1/k)(z1',z2',±sqrt(1-|z|²)),
where z=(z1',z2') is a dimensionless chart coordinate. For a fixed
r_n∈(0,1/4), selected after the routes but before h*, P6 proves
||t_h* q_Dref∘χ_±-a_n(z1'+iz2')||_C1(|z|≤r_n)
 ≤a_n r_n/32.                                        (Q1)
Each chart has one zero in |z|<r_n/16; its real derivative has
least singular value ≥a_n/(2t_h*). On r_n/2≤|z|≤r_n,
|q_Dref|≥a_n r_n/(4t_h*), ∂arg/∂angle≥1/2 and the
chart winding is one. The two oriented surface indices are opposite.
The local inverse q-coordinate has first derivative ≤2t_h*/a_n;
all fixed higher inverse derivatives are finite by P10's recurrence.
These charts and every margin in (Q1) are unchanged along (O3).
They lie on protected CAVITY caps. No continuation of W into the
cavity, nor exposed housing phase-controller eligibility, is inferred.

For each fixed j, the total variation and displacement of the actual
outer ambient map and inverse, normal, physical area, finite regraphs,
pulled complete physical field and conormal are bounded by
C_B,j |a_R|≤C_B,j τe0/v_-.
The inner executed cost is exactly zero in each of those quantities.
The static inner constants and the price of optional inner motion
retain their full n,h*,t_h* dependence; no h-uniform inner price
is claimed. The full source/cost/quantifier ledger is part of the result.

From either tested state, every prescribed smooth real pair of
complete inner/outer normal velocities has a positive paid local
interval inside C_ord. In particular an additional outward motion
of the ENTIRE inner wall crosses the original housing C_b at the
protected top patch, and is not contained in any C_c with c≤b.
Its field maximum is ≤(1+μ/16) times its own starting residual.
It is an AVAILABLE branch, not part of (O5) unless actually executed
and charged. The executed nonzero analytic outer height a_R f
retains no open part of the old outer wall. This is the finite
geometric screen at the genuine scope of accepted4137/ac6. No
macroscopic corridor out of every possible exclusion is asserted.

This is NEW joint initial data at the fixed R7 selected radius,
not migration or parameter renewal of frozen ac6/N58. The outer
step uses no inward continuation of its moved field. A separately
supplied common-field interval for the same profile, if a later
consumer needs one, remains a separate input; this result neither
uses it nor claims a larger interval. No moving-source C1 transfer,
invariant iteration, summable infinite costs or exact equal-FF4 pair
is concluded.

Accepted facts used at their exact scopes:
b0d83d237e1e7fff, ac6edaca56e3ddfa, 428d11a65fe08077,
be009316fe50f7a8, 9c6765dbbdd8695f, edce6d1507222d53,
4137c40c3effdb9e. New source and first-return arguments are internal.

===== END S.md =====

===== BEGIN P.md =====

# R37 complete proof

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This entire proof accompanies
S.md and is not a collection of accepted new lemmas. No gate is made.
R7 supplies a proposed construction; P1–P5 reproduce and check the
needed argument internally. No AUTHOR conclusion is invoked as a
premise. The ordinary first-return method of fact4137 is re-instantiated
below on the NEW deep design, with its own complete physical input.

Notation and all physical objects are defined in S.md. The references
nativeac6, nativeb0, native428, native9c, nativebe and nativeed below
mean the accepted fact IDs printed at the end of S.md. In particular,
the historical AUTHOR headers inside retrieved fact files do not alter
their native accepted status. Only the accepted statements and carrying
proof portions named in SOURCE_COST_QUANTIFIER_LEDGER.md are used.

## P1. The shallow witness is used only to establish nonvanishing

Write nativeac6 for fact_id ac6edaca56e3ddfa, nativeb0 for
b0d83d237e1e7fff, native428 for 428d11a65fe08077, native9c for
9c6765dbbdd8695f, nativebe for be009316fe50f7a8, and nativeed for
edce6d1507222d53. Each use below is of the accepted object at its stated
scope. In particular nativeac6 concerns an initial shallow housing of the
original B, and native428 requires independently supplied full data.

Nativeac6 S1–S6 supplies the actual θ*, the exact finite real Fourier
profile f0, and its original initial shallow gap δ_s>0. Put
b_s=a0-δ_s. These are the same fixed outer stationary data; we do not reselect the Fourier coefficients. The field W used in that
accepted shallow construction is the restriction of nativeb0 W: both
match U_B on the common open exterior and analytic uniqueness glues
them on the collar. The complete L_delta of nativeac6 S2 therefore
equals L_b_s of (D1), including its original-load passive term.

Nativeac6 gives in the EXACT master norm

 V0=A_B f0≠0,
 (Obs L_b_s,V0)_R≥δ_s z0²/2>0,                       (1.1)

where z0 is the positive norm of its actual half-turn-odd Poisson
source. It also gives Jphase(b_s)≠0, Kphase(b_s)>0 and E_b_s>0.
No conclusion about the new deep radius or a deep small-gap formula
is imported from this accepted shallow witness.

For a self-contained price ledger, write this fixed polynomial as
f0(Y_a0(t))=Σ_(m in M0)c_m exp(im·t), where M0⊂Z² is its fixed finite
frequency set, symmetric under negation, and c_-m=conj(c_m). These
are the actual selected nativeac6 coefficients. For each j let
C_ang,j be the finite conversion constant from angular derivatives
through order j to C^j(Σ), using the printed torus metric
a0²dθ²+(R0+a0 cosθ)²dφ² and its derivatives. Then

 ||f0||_Cj≤F_j:=C_ang,j Σ_(m in M0)(1+|m|)^j|c_m|.    (1.2)

Every fixed-order price is finite for the SAME profile, independently
of the later b,n,h. Reversing its sign preserves these bounds. No
Fourier truncation is performed in this consumer. No separate source-price theorem is used here.

## P2. Actual deep Poisson transfer is analytic in the radius

We prove the analyticity needed for (D2), rather than supposing that the
shallow formula g≈-δq remains valid at a deep radius. Fix any real
b_c in (b*,a0). In a compact normal collar of Γ_b_c, write points as
y+rν_c(y). Choose a fixed smooth cutoff χ, equal to one on a smaller
collar and zero near its edges, whose support lies inside |x|<44/k.
For small real t let

 Ψ_t(y+rν_c(y))=y+[r+tχ(r)]ν_c(y),                     (2.1)

extended by identity elsewhere. Then Ψ_t maps C_b_c onto C_(b_c+t),
maps Y_b_c(θ,φ) to Y_(b_c+t)(θ,φ), and is identity near S_(45/k).
For sufficiently small |t| it is a diffeomorphism, as follows from
||DΨ_t-I||<1/2 and the contraction inverse. The collar is chosen
inside the tubular radius and this threshold precedes every later use.

On Ω_c=B_(45/k)\closure(C_b_c), use the fixed zero-inner-trace H¹
space. Let F_t=DΨ_t, j_t=det F_t and A_t=j_t F_t^-1 F_t^-t.
The complete pulled outgoing operator has form

 B_t(u,w)=∫Ω_c(A_t∇u·∇conj(w)-k²j_t u conj(w))
       -〈Λ_45 Tr u,Tr w〉.                            (2.2)

Λ_45 is the FULL outgoing sphere DtN. The reference B_0 is invertible
by the complete exterior inverse in native9c/nativeed; no interior
Dirichlet spectral assumption is used. The entries of A_t,j_t are
analytic in t in every fixed W^{r,∞} coefficient norm: F_t is affine,
its inverse has a convergent matrix geometric series for small complex
t, and its determinant is a polynomial. The possible complex t here
only complexifies pulled coefficients; it does not define a physical
complex obstacle. Thus B_t is holomorphic in operator norm H¹→H¹*,
and, when ||B_0^-1(B_t-B_0)||<1/2,

 B_t^-1=Σ_(l≥0)[-B_0^-1(B_t-B_0)]^l B_0^-1.           (2.3)

This proves local analytic dependence in H¹ with all angular radiation
modes retained. Every real radius has such a neighborhood. Constants
may vary with b_c; no global norm bound is being inferred from (2.3).

Here are the stronger kernel spaces required by the fixed observer.
For x in the closed A_plus annulus, use the fixed outer load of
v_x(z)=exp(ik|x-z|)/(4π|x-z|). The observer is separated from S_45
and Ω_c. The solution of (2.2) with load
〈∂r v_x-Λ_45 v_x,Tr w〉 is the pulled Dirichlet Green function
G_(b_c+t)(x,Ψ_t z). This follows from its zero inner trace and the
complete radiation identity; the actual Green problem is unique.
The load is independent of t, including every x derivative of order
at most two. Near the inner wall the solution is homogeneous with zero
Dirichlet data. The native9c boundary estimates, applied to the
uniformly small coefficient neighborhood, give uniform H^r bounds
on smaller fixed wall collars for every fixed finite r, in terms of
the H¹ norm and these loads.

These bounds also give analyticity in the stronger local spaces.
One explicit justification is to apply the H¹-valued Cauchy formula on
a smaller t circle. Its values have a uniform local H^r bound. Testing
against a dense set of smooth dual functions identifies its coefficient
integrals with elements of H^r with norm at most C_r R^-l. The resulting
H^r-convergent power series agrees with the H¹ series. Shrink the
parameter disk once more if needed. Thus normal traces and fixed-point
evaluations are analytic in t; choose r large enough for the stated
source derivatives. This avoids differentiating an unbounded point
evaluation on H¹.

Poisson reciprocity in native9c gives

 P_(b_c+t),Y_(b_c+t)(u)(x)
 =|DΨ_t(Y_b_c(u))^-tν_c|
        ∂ν_c[G_(b_c+t)(x,Ψ_t·)](Y_b_c(u)).              (2.4)

On the wall in (2.1) the factor is exactly one. The moving physical
AREA is instead J_(b_c+t)(θ)dθdφ; it must not be included a second
time in a point column. The factor, if retained, is analytic as well.
The estimates just obtained hold for each x derivative through two
uniformly on A_plus. Integrating proves the volume H² part of the
Banach-valued analyticity of (2.4).

For the full far field, either use the complete outer-sphere Green
representation after (2.3), or the identity

 F_(P_b,y)(ω)=∂ν_b U_C_b(y;-ω).                       (2.5)

In (2.5) the unit plane exp(-ikω·x) is an indexed mathematical test
defining the Poisson kernel, not additional physical incidence or
measured data. Its fixed outer loads and ω derivatives through order
two are uniformly bounded on S². Apply the same inverse and normal
trace argument, then integrate over the whole sphere. This supplies
analyticity of the FULL H²(S²) component and its correct FF4 factor.
Consequently

 b↦Obs P_b,Y_b(u)

is real analytic into Yplus locally on (b*,a0), uniformly with every
fixed finite source derivative. In particular there is no Helmholtz
shell spectrum in this argument: it uses the exterior of the sealed
housing, where uniqueness holds at every real radius.

The pullback g_b(Y_b(u))=W(Y_b(u)) is real analytic jointly locally in
b,u. Indeed nativeb0 supplies one real-analytic W on a neighborhood
of every compact housing surface strictly outside C_b*. A finite
cover gives a uniform local b power series in any fixed C^r(u) norm.
The same is true of its real and imaginary parts as REAL-analytic
maps. Multiply these functions by (2.4), include the analytic physical
Jacobian J_b, and integrate over the fixed angular torus. It follows
that H_b^0, T_b, D_b and their full far-field maps are real analytic
in the stated observation spaces. The original q_b is analytic by
the fixed-plane version of (2.2) and the same normal-trace argument.

Continuous real-bilinear operations on real-analytic Banach-valued
maps preserve real analyticity by multiplying their convergent local
power series. This includes conjugation, Hermitian pairings, real and
imaginary parts. Thus E_b, N_b and

 Ltilde_b=kE_b D_b c0+N_b T_b                         (2.6)

are analytic THROUGH any real zero of E_b. The normalized L_b need
not be defined there. This is why the denominator is cleared before
applying analytic uniqueness. Pairing Obs Ltilde_b with the FIXED V0
proves exactly the analyticity of Φ in (D2).

## P3. Actual deep nonvanishing and the complete passive normalization

Nativeac6 ensures at its fixed b_s that Jphase(b_s)≠0,
Kphase(b_s)>0 and E_b_s>0. Equation (1.1) gives
Φ(b_s)>0. The product Φ Jphase Kphase is therefore a nonzero real-
analytic function on the connected interval (b*,a0). A nonzero analytic
function of one real variable has isolated zeros: its first nonzero
Taylor coefficient separates each zero; if all coefficients vanished,
the zero germ would extend over overlapping intervals to the whole
connected interval, contradicting the value at b_s. An infinite set
of zeros on the compact I_deep would have an accumulation point inside
(b*,a0), a contradiction. Hence the set (D3) is finite.

Choose any b in the interior of I_deep outside that finite set, and
fix it. For example a predetermined enumeration of rational kb in
this interval has a first member passing the exact three nonvanishing
tests. This is an analytic existence selection, not a numerical
certificate of that rational or a uniform effective lower bound.

The actual W is axisymmetric: rotations about e3 preserve B,p and
the complete exterior problem; nativeed uniqueness, followed by
analytic continuation, identifies the rotated fields. Thus g_b is
independent of φ. Jphase(b)≠0 implies that Re g_b and Im g_b are real-
linearly independent. Otherwise g_b would have one constant phase,
forcing that determinant to be zero. The profile cosφ has nonzero
azimuthal modes ±1 and hence is independent of them. These three real
functions are also complex independent, by taking real and imaginary
parts of a putative complex relation.

If a complex combination of their outgoing far fields vanished,
complete Rellich uniqueness and then the whole Dirichlet trace would
make that same trace combination zero. Therefore G_b^0 is positive
definite and E_b>0. No shallow shell nonresonance was invoked.

We record the optical identity because it cannot be discarded when
transporting the radius. Full reciprocity and conjugated Green flux
give, for real trace profiles u_i,u_j,

 ∫u_iΛ_bu_j=∫u_jΛ_bu_i,
 ∫(u_iΛ_bu_j-u_j conj(Λ_bu_i))
       =2ik〈(P_bu_i)∞,(P_bu_j)∞〉.                    (3.1)

Thus G is real symmetric. Smooth real approximations to point masses
extend this conclusion to the finite atomic rows, since the full
far-field kernel is smooth in its source point. This limiting argument
concerns the separated observations, not finite energy at an atom.
The linked physical-plane load is

 4π(P_bu)∞(-d)=∫Γ_b u q_b dS.                         (3.2)

Since W=U_C_b+T_b and W=0 on the complete outer Σ, Green's imaginary
identity in the full bounded layer B\closure(C_b), with its correct
opposite inner normal, gives

 0=Im∫Γ_b conj(g_b)∂ν_b W
   =Im∫Γ_b conj(g_b)q_b+k||T_b∞||².

It follows that

 -Im(c0* bload(H_b^0))=kE_b, ρ(H_b^0)=1.              (3.3)

This uses the actual layer field, not invertibility in the layer.
In particular the nonzero deep phase determinant does not replace
the optical identity and does not by itself prove an outer angle.

By (3.2), c0* bload(D_b)=J_b(θbar)conj(g_b(y_b))q_b(y_b).
Differentiating the actual quotient ρ at H_b^0 in the real direction
D_b gives

 dρ(H_b^0)[D_b]
  =[-Im(c0* bload(D_b))-2k Re〈T_b∞,D_b∞c0〉]/(kE_b)
  =N_b/(kE_b).                                       (3.4)

Every radiation direction and every conjugation in (D1) is thereby
fixed by the original physical source. The third component of c0 is
zero, but its column and full passive equations remain present.

At the selected b, Φ≠0 implies Obs L_b≠0. Choose f and η exactly as (D4). Since kE_b>0, (D5) follows, and Cauchy–Schwarz gives η≤1. Kernel
representation for A_B f gives (D6) by taking the conjugate-linear
inner product in its first entry. Integration against the real f is
legitimate because all observer kernels are smooth on compact source
walls. This is a source-specific signed full-X pairing. It says
nothing about the norm of the unobserved source mass or the density
of a complex control range.

This proof establishes good radii in every open subinterval of the
deep window, with at most finitely many exceptions for this fixed
test profile and phase choice. It does not evaluate a designated old
radius. If Φ(b_old)=0, (D6) remains the full real-adjoint function to
test. A zero of this one scalar test cannot be upgraded to a complete
annihilator result, and a nonzero scalar test cannot exclude every
other separating covector.

For clarity about the original ac6 parity: f0 is odd under the half-turn
T=diag(-1,-1,1), whereas T_b is axisymmetric. T is an isometry of this
EXACT Cartesian H² plus covariant-sphere norm (each Cartesian derivative
only changes sign). Hence the passive term happens to pair to zero
with V0 at the stationary torus. It is still present in L, in ||L||,
in E_b,N_b, and in every finite passive/physical error. No lower bound
for η is inferred after deleting that term from a norm. The analytic
argument above was deliberately written for the complete Ltilde.

## P4. A finite real source with precisely this leading residual

Keep the chosen b and abbreviate a=a_b, H0=H_b^0, G0=G_b^0,
T=T_b, D=D_b, r=N_b/(kE_b). For the n×n angular grid in S, consider
the Yplus-valued three-column integrand
K(θ,φ)=J_b(θ)P_b,Y_b(θ,φ)a(θ,φ)^t.
It is smooth, including all of its source derivatives, by P2. Its
periodic trapezoidal sum therefore differs from its integral H0 by
O(s^4) in the complete column norm. Here is a written quantitative
check independent of an analytic-strip claim. Apply (1-Δ_angle)^3
to K. Fourier integration by parts gives
||hat K(m)||≤C_6(1+|m|²)^-3. The trapezoidal rule retains only indices
in nZ², with a unit-modulus phase from the shift. Its nonzero alias
sum is bounded by
C_6 n^-6 Σ_(l in Z²\{0})|l|^-6,
a convergent sum. This is even O(s^6), hence O(s^4) for s≤1.
Banach-valued integration is valid because the derivatives are
continuous and the displayed Fourier bound is absolutely summable.

The p0 point is (θbar-s/2,π-s/2). Its contribution is s²D+O(s³),
by the source derivative bound for K. Replace its row by zero as
coefficient bookkeeping only, then perturb the entire real row list
by total size at most s^8. One can do this so every final row is
nonzero, no direction equals ±e3, and all directions are distinct.
At each finite successive choice, zero, two polar lines and the
finitely many previously chosen positive rays have empty interior
in R³. Thus their complement meets every allocated positive-radius
perturbation ball. The p0 row is finally NONZERO. Taking the allocated
ball radii to sum to s^8 pays the stated total error.

The complete finite source therefore satisfies

 H_n=H0-s²D+Z_n, ||Z_n||_Yplus≤C_H s³.                (4.1)

The extra row perturbation error is bounded by
sup_y||Obs P_b,y||_Yplus times s^8. Endpoints remain distinct; there
are exactly n² physical channels, including the small p0 channel.
For fixed n every row has strictly positive norm, but no row lower
bound uniform in n is asserted.

The map H↦ρ(H) is a smooth real rational function of the full load
and far-field quadratic form near H0, with positive denominator.
Since G0>0 and ρ(H0)=1, for all sufficiently small s its neighborhood
has G_n≥λ_min(G0)I/2 and 3/4≤ρ_n≤5/4. Its second derivative is
bounded there by a finite constant obtained by differentiating the
same quotient. Equations (3.4),(4.1) give

 ρ_n=1-s²r+O(s³),
 ρ_n H_n c0=T-s²(Dc0+rT)+O_Yplus(s³).                (4.2)

The O(s³) terms include the complete quadrature, point displacement,
row perturbations, denominator and passive correction. This proves (D7) with a fixed finite C_src; it does not suppress the rT term.

The full real symmetric target is, for j=1,2,3,

 (A_n)j1=Re(b_n,j)/ρ_n-k(G_n)j2,
 (A_n)j2=Im(b_n,j)/ρ_n+k(G_n)j1,
 (A_n)13=(A_n)31, (A_n)23=(A_n)32, (A_n)33=0.         (4.3)

The two definitions of A12=A21 agree because
Re b_n,2-Im b_n,1=kρ_n(G_n,11+G_n,22), exactly the definition of ρ_n.
All entries are real by (3.1). Direct substitution in ALL THREE rows
gives

 (A_n-ikG_n)ρ_n c0=b_n,
 ||(A_n-ikG_n)^-1||≤2/(kλ_min(G0)).                   (4.4)

The inverse bound follows by taking the imaginary part of the
Hermitian pairing and using G_n≥λ_min(G0)/2. Nothing independently
adjusts the incident load or sets the physical third coefficient to
zero.

## P5. All native428 stationary inputs are occupied on the deep housing

We now construct data for a CONSTANT parameter path; no moving-source
claim is needed. Let K0 be the original cavity B_(z1/k)(x0), x0=R0e1.
Since z1<3π/2<3799/800, its closure and a positive collar lie in C_b.
The distance to the core circle is bounded by distance to x0, so the
clearance is at least b-z1/k>0. This replaces the shallow >2/k
clearance; no old clearance constant is reused. The toroidal housing
and its exterior are connected and its complete smooth wall has
positive reach. This pays I1 with the actual deep geometry.

For the finite rows in P4 set ξ_p=r_p/|r_p|. Protect two small caps
about ±e3 that miss these directions. Select one open spherical patch
whose closure misses all entries and those caps. The six original
quadratic cavity controls fit there. Their matrix is positive definite:
a quadratic form ω^T Sω which vanishes on an open spherical patch
vanishes on the whole sphere by its analytic polynomial restriction;
evaluating on coordinate and pair-sum directions gives S=0. Thus the
Gram of the six independent real quadratic restrictions against a
positive supported cutoff has a strictly positive lower eigenvalue.
The support and its collar are fixed before h.

C_b\closure(K0) is path connected. Any path in the torus meeting K0
can be rerouted through a small connected spherical collar about K0
strictly inside C_b. At every inner entry and outer endpoint choose
short straight normal segments in disjoint neighborhoods; their
directions point into the material. Connect their remaining endpoints
by polygonal arcs in this open region. There are finitely many arcs.
Perturb their interior vertices in small open three-dimensional boxes.
For two nonadjacent segments to meet, the difference of their endpoint
affine combinations vanishes for some two segment parameters. This is
three equations with two segment parameters; the resulting bad vertex
set has measure zero, by covering bounded parameter/vertex boxes and
projecting the corresponding affine two-parameter incidence sets.
The same argument avoids self-intersections. Alternatively select
successive polygonal paths avoiding the already fixed finite arcs;
their one-dimensional sets do not separate a three-dimensional open
region. Smooth corners in smaller disjoint balls. Keep the normal
segments untouched and parametrize by actual arclength.

The resulting routes have positive mutual and unintended-wall distances
outside their end collars, positive nonlocal self-separation, bounded
curvature and positive tubular radii. Compactness and finiteness supply
all fixed derivative bounds and 0<ℓ_min≤ℓ_p≤ℓ_max. The route/control
separation is positive. These are I2 for this constant path, with all
actual lengths retained. No path through the unknown drilled-fluid
continuation of W is being used.

For I3 take exactly the nativebe construction in dimensionless z=kx:
the cavity-positive function (|z-kx0|²-z1²)/(2z1), the torus material-
positive function [(kb)²-(sqrt(z1_coord²+z2_coord²)-32)²-z3_coord²]/(2kb)
near the housing wall, and the exact distance-tube functions
(dist(z,γ_p)²-r_p(h)²)/(2r_p(h)) in their fixed tubular neighborhoods.
Here z1_coord,z2_coord,z3_coord are Cartesian coordinates, distinct
from the Bessel zero z1. Extend with the fixed smooth cutoffs as in
nativebe so no unintended wall is introduced. Use the SAME even
probability convolution of min at width h²/100. At the mouths the
straight normal tube meets the wall transversely; the two active
gradients have a fixed angle margin. Other junctions do not meet,
by the clearances already paid. This is the literal circular-tube
construction, not a transported elliptical cross-section.

Let μ² be the unit-disk ground Dirichlet eigenvalue and let γ_cell>0
be the native428 full disk-plus-half-space cell constant. It includes
the original normalized cavity derivative, every transverse tube mode
and the full half-space operator. Set

 β_p=μ^-1 log(|r_p|/[γ_cell sqrt(3/(4π))ℓ_p³]),
 r_p(h)=ℓ_p h(1+hβ_p), t_h=h³exp(-μ/h).               (5.1)

Every β_p is finite for this fixed n. The physical radius is r_p/k.
Take h small enough that h max|β_p|<1/2 and tubes and smoothing lie
below the actual fixed geometric margins. These inequalities are
included with the native428 thresholds, not assumed after freezing h.

P2 and the separated observer supply the whole I4 kernel/conormal
bounds for this single housing, including source derivatives and full
FF4. Equations (4.3)–(4.4) supply I5: a finite real symmetric target,
complete G_n≥g_n I with g_n=λ_min(G0)/2>0 and original load. The
parameter path is constant, so every parameter derivative of these
inputs is zero. Finally C_b⊂⊂B with gap a0-b>0 gives I6. The six
control collar is strictly internal, so it does not enlarge the housing.

Thus the exact hypotheses of native428 are met. Its conclusion gives
all six actual small roots Re Z=t_h² A_n, |u_h|≤C_n h³, one complete
legal D_n,h, genus n², and the full positive channel/reach/inverse
bounds claimed in S. The finite construction is new initial data;
it is not a physical path from the old shallow design.

We spell out the physical error, so that no coefficient is lost. At
these SAME roots let w_h^phys be the three complete moment-normalized
columns, v_h^phys the complete zero-moment original-plane background,
Hhat_h=t_h^-1 w_h^phys, Fhat_h=Hhat_h∞,
Ghat_h=Fhat_h*Fhat_h, bhat_h=4πFhat_h(-d),
chat_h=(A_n-ikGhat_h)^-1 bhat_h, c_n=ρ_n c0.
Then the native identities imply

 U_D_n,h=v_h^phys+Hhat_h chat_h,
 chat_h-c_n=(A_n-ikGhat_h)^-1
       [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].               (5.2)

In particular all three entries of chat_h occur. If e_H bounds the
full normalized column error, Δb bounds the linked load error and
ΔG bounds the full Gram error, then native428 supplies

 ΔG≤(2||F_n||+e_H/(4π))e_H/(4π),
 Δb≤C_ev e_H,
 e_c=2(Δb+kΔG|c_n|)/(kg_n),
 E_n(h)=C_bg K_0 h³+e_H|c_n|+(||H_n||+e_H)e_c→0,      (5.3)

once ΔG≤g_n/2. Its e_H includes actual cap diameters, full aperture
masses and bounded total variation at these same roots. The inverse
bound follows from the positive Ghat_h. Formula (5.3) is a C0
transmission modulus at fixed n; it is not differentiated. Subtracting
(5.2) from U_B=U_C_b+T_b proves (D8). All hidden fluid branches, wall
pieces, rounded mouths, complement and original source are retained.

The routes also leave an actual housing top patch available. Choose
y_top=Y_b(π/2,φ_top) different from all finitely many outer endpoints.
Its distance from the compact route list is positive. A small closed
surface disk about y_top therefore misses all routes and the cavity
control collar. Decrease the initial h threshold so every tube, rounded
mouth and control displacement misses that disk. The one-active-coordinate
property of the smoothed minimum makes the final wall there EXACTLY
∂C_b. At its center the material normal is e3. This extra threshold
does not change any row or route and is imposed only before freezing h.

## P6. Actual protected-cavity q charts, without a shallow-gap assumption

The two protected caps and their doubled fluid-side collars were fixed
in P5 before h. On them the physical wall is the sphere ∂K0 and the
six-control map is the identity. Its material normal is -ω, not +ω.
We now rebuild the local argument in nativebe §9 for the supplied deep
housing data; nativebe's old shallow design is not substituted here.

The complement estimate in native428 P3, equation (3.1), applies to
the I1–I5 data verified in P5:
||w_h,j-φ_j||_H1≤C_n(h^(3/2)+|u_h|).
It follows from the full complementary inverse and the aperture trace
functional on ∂K0: its area is O_n(h²), the ambient trace is L4,
and Hölder bounds its dual norm by C_n h^(3/2). There is no housing
gap in this calculation. The same native428 P6 complementary estimate
gives ||v_h^phys-U_C_b||_H1≤C_n h^(3/2), with U_C_b extended by zero
through C_b. Thus v_h has a finite H1 bound at this fixed design.
The original three modes and complete background are still present.

Recall chat_h=t_h α_h, c_n=ρ_n c0 and the full coefficient error
e_c from (5.3). The exact physical solution and |u_h|≤C_n h³ give
||t_h U_Dn,h∘T_u_h-ρ_n(φ_1+iφ_2)||_H1(B_45/k)
 ≤C_n(h^(3/2)+e_c(h)+t_h).                            (6.1)
This is a comparison on the complete pulled physical space with
zero extensions where needed. Its bound uses all three entries of
chat_h; the limiting third entry being zero does not delete its error.

On each protected collar, T_u_h is the identity. The difference
in (6.1) solves homogeneous Helmholtz and has zero trace on the
fixed spherical patch. The whole actual U_D is homogeneous there:
the volume forcing of the lifts is canceled by that of the full
background through Zα=b. Thus no individual inhomogeneous lift is
mistaken for a homogeneous field.

Apply the fixed-boundary local Dirichlet estimate of native9c Part II
on nested larger and smaller cap collars. Tangential difference
quotients and the equation for the highest normal derivative bound
every fixed H^r norm by the H1 bound in (6.1). Choose r large enough
for the normal trace and one tangential derivative. Since
∂ν_D φ_j=-q_cav sqrt(3/(4π))ω_j, this yields
||t_h q_Dn,h∘χ_±-a_n(z1'+i z2')||_C1(|z|≤r_n)
 ≤C_cap,n(h^(3/2)+e_c(h)+t_h)=:e_q,n(h)→0.             (6.2)
Here 0<r_n<1/4 is fixed inside the protected doubled caps, and
a_n=-q_cav ρ_n sqrt(3/(4π))>0 is independent of h. All geometry
and regularity constants in this estimate belong to the selected
deep data. In particular the old >2/k cavity clearance is replaced
by the actual b-z1/k>0.

Include e_q,n(h*)<a_n r_n/64 in the initial h intersection. This
gives strict slack for (Q1). Write t_h*q_D∘χ=a_n z+E(z) in real
coordinates. The map z↦-E(z)/a_n maps the closed r_n/16 disk
strictly into the r_n/64 disk and has derivative norm <r_n/64<1/16.
It is a contraction, so it has a zero there. On the full r_n disk,
integration on line segments gives
|a_n(z-z')+E(z)-E(z')|≥(a_n-||DE||)|z-z'|.
Thus the zero is unique, the real derivative has least singular
value at least a_n/(2t_h*), and the chart is injective.

On r_n/2≤r≤r_n, the value error divided by a_n r is at most 1/32,
and the angular derivative error divided by a_n r is at most r_n/64.
The weaker bounds 1/8 and 1/16 give
Im(conj(t_h*q)∂θ(t_h*q))≥(1-1/8-1/16-1/128)a_n²r²,
|t_h*q|²≤(1+1/8)²a_n²r².
Their quotient exceeds 1/2, and |q|≥a_n r_n/(4t_h*).
The homotopy a_n z+tE(z) never vanishes on these circles, so the
chart winding is one. The two spherical coordinate charts have
opposite surface orientation, giving opposite oriented indices.

The inverse derivative bound follows from the least singular value.
All higher fixed q derivatives are finite by the same local PDE
induction. Differentiating q∘q^{-1}=Id supplies the higher inverse
bounds recorded in P10. These are actual cavity q coordinates,
not coordinates of a limiting source. They do not give an exposed
housing phase generator and require no extension of W into K0.

## P7. Independent physical class and finite caps

### P7.1. Outer neighborhood before the finite source

The outer body is still the original B of nativeac6. Its §§5.1–5.4
are statements about that body's complete forward problem, independent
of the inner material and its gap. They apply to f0 and to -f0 with
the same second derivative and norm bounds. Use the once-selected
sign f in (D4); neither the old shallow physical seed nor its input
phase charts enter.

For clarity, the mechanism is the following. On the fixed collar use
Ψ_B[β]=Id+χ_B(r)β(y)ν0. Put F=DΨ_B, j=det F and
A=j F^-1F^-T. For ||β||_C6≤r_B, reduced if needed before n,h,
||F-I||<1/4 and the inverse is given by the global contraction.
The exact transformed normal and physical area are
ν_β∘Ψ_B=F^-Tν0/a_β, dS_β∘Ψ_B=j a_β dS0,
a_β=|F^-Tν0|.                                       (7.1)
Uniform C2 control gives positive complete reach r_out by injectivity
of the normal-coordinate map on a compact fixed-width cylinder.
This is the quantitative normal-bundle argument in nativeac6 §5.1,
not only a curvature bound.

The fixed weak space is the complete exterior of B truncated at 45/k.
Its form is
A_β(u,w)=∫(A∇u·∇conj(w)-k²j u conj(w))
            -〈Λ_45 Tr u,Tr w〉.                     (7.2)
The full sphere DtN and the original plane load ℓ_p remain unchanged
because Ψ_B is identity near that sphere. Matrix product/inverse
differentiation gives finite first and second operator bounds C1,C2.
The Neumann bound from the reference COMPLETE inverse gives K0,B.
For u_β=A_β^-1ℓ_p along the direction f,
u'_β=-A_β^-1A'_βu_β,
u''_β=A_β^-1[2A'_βA_β^-1A'_β-A''_β]u_β,
||u''_β||_H1≤(2K0,B³ C1²+K0,B² C2)||ℓ_p||.           (7.3)
All coefficient derivatives include the fixed profile norm.

The sphere trace and full outgoing Green representation have a
finite operator norm C_obs into Yplus: the volume observer has
distance at least 1/k from the sphere, and the complete FF4 kernels
and their first two angular derivatives are smooth on compact sets.
Thus (7.3) gives M,L_resp in (O1), including all angular modes.

The Eulerian velocity of the wall is fν0 in reference coordinates.
Its current physical normal component is f[β]=f ν0·ν_β. Differentiating
the COMPLETE zero trace gives derivative -P_B[β](q_B[β] f[β]).
Because the observation coordinates are fixed, this proves the exact
first derivative in (O1). It uses the current scalar q_B, normal,
area and exterior problem. No U_D-derived conormal is substituted.

On nested complete outer collars, native9c Part II gives
||u||_H4≤C_reg(||L_βu||_H2+||u||_H1).
Its coefficient bounds use β through C6. Differencing the equations
gives H4 Lipschitz dependence on β; trace H4→H^(5/2) for the
normal derivative and the surface embedding into C1 give the actual
conormal bounds. In fact q_B[β]∘Ψ_B=a_β∂ν0 u_β, exactly.
Fix twice these uniform caps as K_B,H_B,Q_B, so all selected states
have strict margins. The response-norm bound follows by reducing
r_B using the mixed-direction bound and v>0.

Define e_* and every outer constant by (O2) now. This step uses the
deep δ only as a positive geometric separation allowance. It does
not use a shallow approximation, n,h*, an inner inverse or a desired
future residual. Every fixed higher outer price is finite for the
same polynomial f. There are no order-dependent choices of h.

### P7.2. Complete inner caps after the one physical initialization

Take D_ref=D_n,h* after P8's intersection. Native428's full inverse
bound M_D includes its three-mode Schur block, the entire complementary
space, physical load and hidden fluid. Let B_j be finite upper bounds
for the reference identity charts as in S. The initial inner map
is exactly Id; using the harmless larger K_s=B_1^6M_D leaves the
native4137 norm convention explicit. Indeed an ambient map with map
and inverse first-derivative bounds B_1 has each H1 composition
norm ≤B_1³: the L2 change of variables costs B_1³ and the gradient
squared costs B_1^5, both ≤B_1^6. An inverse on the fixed reference
space includes TWO such factors, hence B_1^6 M_D.

Choose actual compact fluid core arcs through all channels. They
have positive distance c_ref from the closed material. Their
transport under an admitted inner map is part of the marking;
no informal circular radius is used after an arbitrary deformation.
Set c_s=c_ref/B_1. The initial clearance is ≥c_s and the initial
reach is ≥r_s=c_geo h*²/k, both strictly larger than their class
lower thresholds. Initial map displacement is zero.

For any independent admitted Ψ_D with displacement/inverse C6 cap
G_6, pull the complete problem to Ω_ref=B_45/k\closure D_ref.
The form is (7.2) with the new F,j,A and unchanged sphere/load.
Here ||F||,||F^-1||≤1+G_6, so A≥(1+G_6)^-5 I and
||A||_W3,infinity+||j||_W3,infinity is bounded by an explicit finite
product-rule polynomial in 1+G_6. On the fixed reference collars,
the tangential difference quotient proof in native9c II.2 therefore
has uniform constants; two further differentiations and the positive
normal coefficient yield
||u||_H4≤C_Ireg(G_6) K_I ||ℓ_p,ref||                  (7.4)
WHEN the actual full inverse test <K_I holds. This does not infer
a full inverse from bounded geometry. The source's full inverse
was paid independently by native428.

Because u=U_D∘Ψ_D vanishes on the complete reference wall,
q_D∘Ψ_D=|F^-Tν_ref| ∂ν_ref u,
dS_D∘Ψ_D=j|F^-Tν_ref|dS_ref.                        (7.5)
Trace and Sobolev embedding bound the scalar C1 conormal by
C_Inorm C_Ireg K_I||ℓ_p,ref||. Take H_I,Q_I to be twice these
bounds plus one. These are finite recipes determined without a
residual. The initial inverse is ≤K_s=K_I/4; field and conormal
norms are below half their enlarged caps. All higher fixed-order
bounds follow by differentiating (7.4)'s local equation with its
actual finite higher coefficient and atlas norms.

The reference q charts of P6 are additional actual information.
No step of the five-test definition uses them to avoid a full
inverse or to divide by q. Along the executed outer motion the
inner material, its physical operator and q do not vary at all.

## P8. One simultaneous initial n,h*, and every input test

All b,f,ell,v,η,C_src,r_B,K_B,H_B,Q_B,M,L_resp and e_* have been
fixed before this stage. Select one sufficiently large EVEN n so
the P4 Gram/passive bounds hold and
C_src s≤ηell/32, (1+η/16)s²ell<e_*/8.                (8.1)
Every right side is fixed and positive. Construct its real rows,
routes, protected patches and six controls as in P5, retaining
the original p0 channel and every actual length. The resulting
native428 thresholds and finite geometric constants can depend
on n.

Now choose one strictly positive h* below their finite intersection:
h* max|β_p|<1/2; all route/tube/rounding/control clearances;
the six-root threshold; ΔG≤g_n/2; the top housing patch threshold;
E_n(h*)≤ηs²ell/32; and e_q,n(h*)<a_n r_n/64.          (8.2)
Each is eventually true at this fixed n, by native428 and P6.
Thus a positive interval satisfies them. No infinite collection
of order-dependent smallness conditions is imposed: C1 controls
the q charts, C6 controls the ordinary receiver, and every higher
fixed derivative is finite for this same smooth body.

Freeze n,h*, rows, routes, roots and all physical data. Declare
D_ref and the inner caps of P7.2 from that full data BEFORE checking
any receiver predicate. From (D8), (8.1)–(8.2),
R0=s²L+ε0, ||ε0||_Yplus≤ηs²ell/16,
(1-η/16)s²ell≤e0≤(1+η/16)s²ell<e_*/8.               (8.3)
The actual response at β=0 is V, so
(R0,V)_R≥(η-η/16)s²ell v,
θ0≥(η-η/16)/(1+η/16)≥15η/17>7η/8.                 (8.4)
This is an actual full-X residual angle, not the source phase
determinant or source Gram rank.

Test 1 holds at β=0 with the outer caps of P7.1. Test 2 holds
with the strict margins of P7.2 and the literal source geometry.
Test 3 holds because closure D_ref⊂closure C_b and the original
outer wall is at distance δ from C_b; the complete CB statements
and support bounds are native428 conclusions for the verified
input data. Distinctness follows from δ>0.
Test 4 follows from (8.3)–(8.4), v_-<v<v_+ and μ=η/8.
For test 5,
2e0F_6^+/v_-<r_B/256,
δ-2e0F_0^+/v_->255δ/256,
Mτe0/v_-², L_resp τe0/v_-²<1/512.
These are stronger than its declared thresholds. The actual initial
pair therefore passes the entire independently defined C_ord.

This order of choices is what resolves the possible inner-scale
circularity: the large M_D is included in the inner membership
caps and in OPTIONAL inner prices, but not in the outer residual
threshold e_*. The inner problem is unchanged during (O3).
It is not an assertion that a frozen old residual can be reduced
below a threshold by reselecting n or h.

## P9. Complete physical step and all five output tests

### P9.1. Whole-path estimate for the independent rule

At any input in C_ord, set v_c=||V[β]||, e=||R|| and
θ=(R,V[β])_R/(ev_c), so 0<θ≤1 and a=τθe/v_c.
The reserve tests keep β+uaf inside the full outer forward ball
and its gap above δ/2 for 0≤u≤1. Thus (O1) applies throughout
the ACTUAL physical segment, with D fixed.

Let N_u=R(u)-R+uaV[β]. The current finite response estimate gives
||N_u||_X≤M u²a²≤u²τθ²e/16.                          (9.1)
For the linear vector,
||R-uaV||²=e²-uτθ²e²(2-uτ), ||R-uaV||≤e.
Adding the two nonlinear terms yields
||R(u)||²≤e²-uτθ²e²
 [2-uτ-u/8-u³τθ²/256]≤e²-uτθ²e².                   (9.2)
The bracket exceeds one because τ=1/4, u≤1 and θ≤1.
Consequently the complete path has maximum e, and θ>μ gives
the fixed contraction q=sqrt(1-τμ²)=sqrt(1-η²/256).
No preprocessing or error increase is hidden. At the endpoint,
||R(1)||≥e-av_c-Ma²>(3/4-1/64)e=47e/64>0.            (9.3)
This excludes an unrecorded zero residual in the angle denominator.

### P9.2. Output occupancy for the one actual deep input

Now use the stronger actual input (8.3)–(8.4), with β=0.
Its output height satisfies
||af||_C6≤τe0F_6^+/v_-<r_B/2048<r_B/4,
gap_1≥δ-τe0F_0^+/v_->2047δ/2048>15δ/16.             (9.4)
Thus test 1 and test 3 hold throughout with all actual outer
field, conormal, inverse and normal-chart bounds. In particular
q_B at the endpoint is the new physical conormal of B[af].

The inner body, full inverse, fluid cores, q, charts, all roots
and every coefficient of its actual physical solution are
LITERALLY unchanged. The separate exterior scattering problem
for D contains no B boundary. Hence test 2 and every additional
margin of P6 remain unchanged. No moving-source transmission
estimate is needed to make this statement.

The residual is positive by (9.3) and e1≤e0<e_*/8.
The response norm belongs to [3v/4,5v/4] inside (v_-,v_+).
To evaluate the endpoint angle, write A=(R,V)_R,
ΔV=V[af]-V, N=R1-R+aV. All are actual observed fields.
Then
(R1,V1)_R=(1-τ)A+(R-aV,ΔV)_R+(N,V+ΔV)_R.            (9.5)
Divide the first error bound by A=θev_c. Since ||R-aV||≤e
and ||ΔV||≤L_resp a, its ratio is at most
L_resp τe/v_c²<1/16.
Also ||ΔV||/v_c≤L_resp τθe/v_c²<1/16, giving
||V1||/v_c≤17/16. The second error divided by A is at most
(Mτe/v_c²) τθ(17/16)<17/1024<1/16.
Thus (R1,V1)_R>(5/8)A. With e1≤e,
θ1≥10θ/17≥35η/68>η/2>μ.                             (9.6)
This proves the complete output test 4 with the current field,
normal, physical area, transported real profile and outgoing solver.

Finally,
||af||_C6+2e1F_6^+/v_-
 ≤(τ+2)e0F_6^+/v_-<9r_B/2048<r_B/2,
gap_1-2e1F_0^+/v_-
 ≥δ-(τ+2)e0F_0^+/v_->(1-9/2048)δ>δ/2.               (9.7)
Both response reserves decrease with e1≤e0, so they remain
<1/512. Test 5 is paid with the SAME constants. This establishes
all independent input and output tests for the actual first return.
The stronger θ0 bound even gives θ1≥150η/289; (O4)'s weaker
35η/68 bound is convenient and sufficient.

No argument in P9 needs η uniformly bounded below in b.
For this one selected b it is fixed positive BEFORE n,h, which
is the correct initial quantifier. Nothing here proves that
every further C_ord call returns: the angle may be spent by
later calls, and that separate renewal problem is not renamed.

## P10. Complete per-body finite costs, charts and inverses

The outer physical path is the complete ambient graph
Ψ_u=Id+uaH_f, H_f(y+rν0)=χ_B(r)f(y)ν0.
For each fixed j let T_j=||H_f||_Cj. They are finite sums
of the fixed collar derivatives and F_j. If
f=Σ_(m∈M0)c_m exp(im·(θ,φ)), then
F_j≤C_ang,j Σ_(m∈M0)(1+|m|)^j|c_m|.                  (10.1)
The SAME finite M0 and coefficients are used at every order.

The forward displacement and its total path variation are
≤|a|T_j. The inverse is defined by Ξ_u+uaH_f(Ξ_u)=Id.
For j=0 this bounds Ξ_u-Id; for j=1 invert I+uaDH_f.
For j≥2 differentiate Ψ_u∘Ξ_u=Id:
D^jΞ_u=-(DΨ_u∘Ξ_u)^-1
 Σ_(π partition, |π|≥2)
 (D^|π|Ψ_u∘Ξ_u)[D^|Q1|Ξ_u,...,D^|Q_|π||Ξ_u].        (10.2)
All inverse derivatives on the right have lower order.
Every derivative of Ψ_u of order ≥2 contains a factor a.
Differentiating the recurrence in u also gives finite total
variation bounds. Thus
||Ψ_u-Id||_Cj+||Ξ_u-Id||_Cj
 +∫_0^1(||∂uΨ_u||_Cj+||∂uΞ_u||_Cj)du≤C_map,j|a|.   (10.3)
No uncharged coordinate composition is used.

The exact normal/area formulas (7.1), their positive denominators
and (10.2) give analogous C_j|a| displacement and variation
bounds for normals, physical area density and its reciprocal.
The complete normal-coordinate map at every point has the
uniform least singular/separation margins from P7.1. Regraphing
over an intermediate wall uses its normal projection and the
inverse recurrence (10.2); it has finite C_j|a| costs. On this
small path a fixed finite atlas suffices, and no new observer
identification is needed.

For the full outer physical field use (7.3), then the forced
difference equation
L_β(u_β-u_0)=-(L_β-L_0)u_0
on the fixed complete outer collars. At order j, product
differentiation uses finitely many derivatives of coefficients
and u_0; tangential difference quotients and the positive
normal coefficient yield the required H^(j+4) bound.
Combining the full H1 inverse and these estimates gives
C_field,j|a| for the pulled field difference and total
variation in every prescribed fixed Sobolev/smooth seminorm,
including the complete wall conormal. The corresponding whole
FF4 and observation derivatives follow from the fixed sphere
map. These constants depend on B,f and the declared order,
and are fixed before n,h. They are costs on the complete OWN
exterior, not inward continuation norms of the moved field.

For D_ref the executed ambient map is Id at every u. Its
displacement, inverse variation, normals, physical area,
regraph cost, full field, conormal and q-chart variation
are all zero. Its static inverse bound M_D, root vector,
tube radius and r_s are retained, not suppressed.
The chart inverse for q_D on each P6 disk is also fixed.
If F(z)=q_D∘χ_±, its first inverse derivative is ≤2t_h*/a_n.
For j≥2 it satisfies the same partition formula (10.2) with
Ψ replaced by F and Ξ by F^-1. Each derivative D^rF is
finite from P6's actual local PDE, so this recursively defines
finite inverse q-chart constants I_j. The physical inverse
chart is χ_±∘F^-1 and includes the finite derivatives of χ_±.
The ambient normal-chart inverse on the entire inner wall
is paid by its fixed positive reach and reference atlas.

Since |a|≤τe0/v_-, the outer costs in this paragraph are
bounded by C_B,j τe0/v_-. The pair's complete inverse is
bounded by max(K_I,K_B) in the declared reference norms.
No assertion about sums of infinitely many such prices is made.

## P11. Actual independent inner freedom and the finite geometry screen

Fix either the tested input or its first output, with outer body
held fixed for this paragraph. Every C_ord test has strict slack,
e<e_*/8 and angle ≥η/2=4μ. Let E=D_ref and take a complete
two-sided collar of ∂E of width
ρ_E<min(r_s/8,δ/128,1/(4k)).
For any prescribed real smooth normal velocity w on the ENTIRE
wall set
H_w(y+rν_E)=χ_E(r)w(y)ν_E, Ξ_z=Id+zH_w,
T_j(w)=||H_w||_Cj.                                   (11.1)
For |z|T_1<1/4 this is a complete ambient diffeomorphism and
the recurrence (10.2) gives every fixed inverse/map price.
It treats cavity, channel, mouth and housing walls together.

On the fixed E weak space, the entire physical operator obeys
||A_E(z)-A_E(0)||≤c_E|z|T_1. Put M_E≤M_D for its complete
inverse at zero. If M_E c_E|z|T_1<1/4, the full inverse is
≤4M_E/3. Because D_ref=E in this stationary construction, no
source-path map is needed. Including any chosen chart norm
conversion B_1, the reference inverse perturbation is bounded
by B_1^6 c_E|z|T_1; imposing K_s times this <1/4 keeps
the inverse <4K_s/3<K_I.

The resolvent identity and fixed outer sphere operator give
||Obs(U_Ξ_z E-U_E)||_Yplus≤C_Efor |z|,
C_Efor=(4/3)C_Eobs M_E² c_E T_1 ||ℓ_p,E||.            (11.2)
This is an actual finite inner price with its full t_h^-2
dependence through M_E. The complete collar difference equation,
with H2 forcing bounded by C_E |z|T_6||u_0||_H4,
and the exact scalar formula (7.5) give finite C_E4,C_Eq:
||u_z-u_0||_H4≤C_E4|z|T_6,
||q_Ξ_z E∘Ξ_z-q_E||_C1≤C_Eq|z|T_6.                  (11.3)
Every fixed higher-order estimate follows by the finite
product/elliptic recurrence. This does not differentiate
the normalized thin-channel source transmission.

To preserve reach, apply the complete normal-bundle argument
to N_0(y,r)=y+rν_E on |r|≤3r_s/4, where it is injective.
Finitely many smaller convex charts have a positive least
singular value σ_geo; parameter pairs outside the chart
diagonal neighborhoods have positive image separation d_geo.
The exact normal formula gives
||N_z-N_0||_C1≤C_N|z|T_2. Choose this below σ_geo/8
and its C0 bound below d_geo/4. Comparing to the central
differential on each smaller chart proves local injectivity;
the separation handles the other pairs. Thus the new normal
map is injective through 3r_s/4. Every nearer point has a
minimizing normal footpoint, so the new reach is ≥3r_s/4.
Transported core arcs have clearance
≥(1-|z|T_1)c_s>3c_s/4 by the global lower Lipschitz bound.

Choose z_bar>0 smaller than half all the finite positive
tolerances just specified, and also so
C_Efor z_bar<μe/16,
z_bar T_0<δ/128,
all map, field, inverse and reserve changes
  <half their already proved strict slack.           (11.4)
These last tolerances have explicit finite Lipschitz constants:
maps/inverses from (10.2), H4 and q from (11.3), inverse from the
resolvent identity, reach from the preceding normal map, gap
from displacement and residual from (11.2). The next-use tests
are finite sums of these quantities. Thus (11.4) is a finite
minimum of positive numbers on the SAME fixed n,h*. It is not
an assumption that an unknown target has an affordable inverse.

If the extra cavity q-chart markings are retained, impose also
t_h* C_Eq z_bar T_6<a_n r_n/64. Combined with P6's stricter
initial error this preserves (Q1) in the transported charts
and all weaker derivative/annulus bounds. Their inverse
recurrences have finite new bounds on this compact small
interval.

The outer response V is unchanged on this inner branch.
The residual perturbation is ≤μe/16, so its angle is at least
(4μ-μ/16)/(1+μ/16)>μ and its norm lies between
(1-μ/16)e and (1+μ/16)e<e_*.
Consequently the entire local inner branch stays in C_ord,
with residual maximum ≤(1+μ/16)e and costs C_E,j z_bar
at each fixed order.

For w=1 on the ENTIRE inner wall, the protected housing top
point is sent to y_top+ze3. Its normal is e3 and its wall
was exactly ∂C_b. In local normal coordinates material points
just inside that moved wall have x3>b. Thus for every
0<z≤z_bar the actual deformed material is not contained in
C_b or any concentric C_c with c≤b. This is a physical
available release at either actual tested state, with its
own full inverse and field budget. It is not a transport of
a source row or a presumed continuation through a drilled route.

Outer freedom is also complete. For a prescribed real smooth
normal velocity g on ∂B[β], its reference-height direction is
(g∘Ψ_B)/(ν0·ν_β∘Ψ_B), whose denominator has the fixed positive
normal-chart bound. The actual complete outer inverse and the
mixed-direction version of (7.3) pay its finite local price.
For specified simultaneous inner and outer velocities the
prices add and the gap change is bounded by the sum of
displacements. Strict class slack then supplies a positive
interval in C_ord. This is operational freedom on both
complete walls, not an arbitrary-target surjectivity assertion.

Finally the executed outer height is a_R f with a_R>0 and
f a nonzero analytic polynomial. It cannot vanish on an open
surface patch: an analytic function zero on such a patch is
identically zero on the connected torus, contradicting V≠0.
The new outer wall therefore retains no open piece of old Σ.
The class is not confined to the stationary inner housing,
as the priced branch above demonstrates. These are the finite
screening claims at the scope of accepted4137 HP7–HP8.
The executed rule moves B, so no fixed-B escape hypothesis
is being declared satisfied by merely renaming a fixed-B path.

No macroscopic route out of every conceivable nonzero-field
region is supplied. No deeper continued field of the moved
B is used anywhere in this proof. If a later method demands
such a corridor or a common-field interval, it must specify
and pay it separately. This preserves the pinned task's finite
geometry requirement without claiming an infinite invariant
class or an exact root inside this local guard.

## P12. Dependency, non-transfer and quantifier audit

The only shallow-gap assertion used is the accepted witness
in P1 at nativeac6's radius b_s. It proves a scalar analytic
function is nonzero somewhere. Its small-gap formula
g_δ/δ→-q_B is NEVER asserted at the selected deep b.
The old >2/k cavity clearance is replaced by b-z1/k>0.
The native4137 affine source excursion, its common collar
and its literal source path are not imported: this R37 seed
is the constant-family428 deep construction.

The exposed-housing q-chart mechanism with a feedback row
is not transferred. The new row list has R7's small nonzero
p0 row, not that feedback row. C_ord has no such hypothesis.
For this specific body, P6 separately proves actual protected
cavity q charts from the full lifts and background. Those
charts are not asserted to provide an exposed phase-control
operator, a common-field path, or source-row differentiation.

Every new assertion lives in this one proof. R7/R6 and
other AUTHOR packets are not predecessors. P1–P5 rebuild
the stationary source; P6 rebuilds the new deep cavity
charts; P7–P11 prove the receiver using only native forward
mechanisms at their genuine scopes. The support, full
original load, complete far field, third coefficient, all
Gram cross terms and hidden fluid are retained.

The order is:
fixed k,d and outer f0,θ* → selected good deep b and sign →
complete source direction and all outer prices/e_* →
one sufficiently large even n and its finite routes/caps →
one strictly positive h* for ALL finite source, root, geometry
and q-chart tests → independent inner caps → actual input
qualification → one physical outer step → actual output tests.
After qualification no choice in this list changes.

If an independently proved common-field interval for the same
profile is later supplied, an initial bound a_R≤α_CW can be
added BEFORE n,h by e0≤α_CW v/τ. This observation is not
used in the theorem and does not establish that interval.
The present ordinary step only uses each body's own exterior.

The result is a complete AUTHOR candidate for finite first
ordinary return at a new deep member. Native verification
has not been requested or performed. No invariant renewal,
fixed-state arbitrary precision, infinite summable budget,
macroscopic escape or exact CB counterexample follows.


===== END P.md =====

===== BEGIN RESULT.md =====

# R37 result

execution_backend: PHAROS. AUTHOR_UNVERIFIED. fact_id=null.
Route worth continuing: YES. No verifier submission was authorized or made.

The whole candidate qualifies an actual first ordinary return on a
NEW deep design at the already selected R7 good radius. It keeps
the exact ac6 finite Fourier profile up to R7's sign, the complete
master X/Yplus, original coefficient-one plane, full finite source,
all three physical coefficients and Gram entries, complete background,
six roots, physical channels and both own exterior problems.

The R7 stationary source argument is rebuilt internally from the
accepted facts. One initial n,h* pays a sharper η/16 relative source
error, every physical source/geometry requirement, and actual protected
cavity conormal charts. All five independent native4137 C_ord tests
are proved for the actual input and output at those same parameters.
The updated angle is at least 35η/68>η/2>μ, the complete path maximum
is the pre-step e0, and e1≤sqrt(1-η²/256)e0 with e1>47e0/64.

The cavity q charts are actual rank-two zeros, with paid annulus,
winding, inverse and all fixed higher-chart costs; they remain
unchanged because the inner body is fixed during the outer step.
The new outer q, normal, area and full inverse are evaluated on the
actual moved outer wall. There is no inward-continuation assumption
for that outer-only step and no moving-source C1 transmission claim.

The full per-body ledger records all static inner inverse dependence,
zero inner executed motion cost, and the finite outer costs. A separate
paid complete inner normal motion from either tested state stays in
C_ord and crosses the selected housing. The outer output retains no
open old-wall patch. This is the finite geometric screen of accepted4137,
not a macroscopic escape corridor or an exact root certificate.

The shallow small-gap approximation is used only at its accepted
radius to witness nonzero analytic pairing; it is not extended to the
deep radius. The old >2/k cavity clearance is replaced by b-z1/k>0.
Exposed housing q charts from the old feedback design are not transferred;
C_ord does not require them, and the newly proved charts are on the
protected cavity caps.

Scope: one NEW joint initial finite member and its actual first
ordinary return. No change to frozen ac6/N58, no source-row derivative,
no deeper common-field claim, no universal invariant controller,
no infinite summable trajectory, and no exact distinct equal-FF4 pair.
All new mathematics remains AUTHOR pending independently authorized
whole review and any main-controlled gate. The old packets are preserved.

Recommended next step: independent WHOLE review of S/P and the full
ledger, especially the deep native428 input checks, protected cavity
q-chart extension, pre-n,h outer thresholds and all five post-step
tests. Moving-source transmission/renewal remains with its separately
assigned workers. No automatic successor is started here.


===== END RESULT.md =====

===== BEGIN SOURCE_COST_QUANTIFIER_LEDGER.md =====

# R37 source, cost and quantifier ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED, fact_id=null.
This ledger is part of the same whole S/P, not a separate result.

## Accepted dependencies and exact use

| Fact ID | Used scope | What is not transferred |
|---|---|---|
| b0d83d237e1e7fff | Actual stationary W on all G_C_b*, equal to original U_B; real analyticity on compact housing neighborhoods | Moving outer continuation, any cavity or whole drilled-fluid continuation |
| ac6edaca56e3ddfa | Exact θ*, f0, shallow nonzero full-source witness; generic outer normal chart, full outgoing inverse, current-normal derivative and Yplus Taylor bounds, proof §§5.1–5.4 | Its frozen shallow seed, its numerical gap, exposed q-chart controller or invariant iteration |
| 428d11a65fe08077 | Full I1–I6 constant-family transfer after P5 supplies every input; six roots, original load, full Gram/background/coefficients, positive reach/channels, complete inverse; P3 lift estimate and P6 background estimate | A new family without the I1–I6 checks; normalized parameter C1 transmission; moving source rows |
| be009316fe50f7a8 | Original complete cavity kernel, six quadratic controls, cell/rounding definitions; protected-cap proof mechanism rebuilt in P6 | Its >2/k shallow cavity clearance or its literal old body |
| 9c6765dbbdd8695f | Full inverse/shape/Poisson calculus; Part II actual H4 and scalar-conormal estimates, normal and area factors | An h-uniform complete thin-body inverse or an exposed phase chart at the new housing |
| edce6d1507222d53 | Complete original source, outgoing uniqueness, reciprocity and FF4/ordinary-field normalization | Extra physical incidence or omitted angular modes |
| 4137c40c3effdb9e | Its exact independent five-test C_ord architecture and complete ordinary-return/local-inner method, reinstantiated in P7–P11 | The old correlated affine source path, old state, or q-zero requirements from the different ac6 class |

No external paper theorem is newly imported. external_refs=[].
R7 GM66ce1b8903d3cef3 and its complete natural133334 were read as
AUTHOR evidence. Their needed mathematics is reproduced in P1–P5,
not cited as a predecessor. R36 is not a premise. The main receipt
GM0258fa440c98981a was read in full.

## Physical source, including the terms that are easy to lose

At the selected b:
H0=P_b(Re g_b,Im g_b,cosφ), c0=(1,i,0), E_b=||H0∞c0||².
The leading source is D_b c0+[N_b/(kE_b)]T_b, with N_b containing
the complete linked load and the full far-field cross pairing.
The passive term stays in L and its norm even when parity makes
its pairing with V0 zero.

The actual shifted deleted row contributes s²D_b+O(s³), not
s²D_b+O(s4). The O(s³) term is retained. The replacement row is
nonzero; its channel remains present. Raw quadrature is controlled
in complete Yplus; all source row errors are measured after the
physical-area Poisson map.

The exact finite passive matrix uses every row j=1,2,3:
A_j1=Re b_n,j/ρ_n-kG_n,j2,
A_j2=Im b_n,j/ρ_n+kG_n,j1,
A_13=A_31, A_23=A_32, A_33=0.
Its symmetry follows from the actual optical quotient, and
(A_n-ikG_n)ρ_n c0=b_n in all three equations.

At the same six physical roots:
U_D=v_h^phys+t_h^-1 w_h^phys chat_h,
chat_h=(A_n-ik Ghat_h)^-1 bhat_h.
The actual third coefficient is not prescribed to be zero.
With g_n=λ_min(G_b^0)/2,
ΔG≤(2||F_n||+e_H/(4π))e_H/(4π),
Δb≤C_ev e_H,
e_c≤2(Δb+kΔG|ρ_n c0|)/(kg_n),
E_n≤C_bg K0 h³+e_H|ρ_n c0|+(||H_n||+e_H)e_c.
The full background, all higher tube modes and cap measures remain.
No differentiation of E_n is used.

## Exact native428 inputs for the constant deep family

| Input | Actual certificate in this packet |
|---|---|
| I1 | C_b legal; b-z1/k>0, with z1<3π/2<3799/800; fixed positive reach and margin inside 44/k; cavity control collar strictly interior |
| I2 | n² finite nonzero real rows, separated entry directions avoiding poles, fixed distinct outer nodes, disjoint smooth normal-ended routes with actual lengths; positive tubular, mutual, wall and protected-patch clearances |
| I3 | Original signed housing/cavity functions and literal circular distance tubes; original even smoothed minimum at h²/100; only declared transverse junctions |
| I4 | Complete sealed-housing inverse, physical-area kernel and source derivatives into Yplus; full FF4 and actual conormal bounds |
| I5 | Real symmetric A_n, linked b_n, full G_n≥g_n I; every parameter derivative zero because this supplied family is constant |
| I6 | C_b⊂⊂B with actual fixed gap δ=8/k-b>0 |

The positive h intersection includes geometry, all roots, ΔG, E_n,
protected housing patch and the NEW actual cavity q-chart modulus.

## Five tests, with the same constants at both states

| Test | Actual input | Actual first output |
|---|---|---|
| Outer geometry/inverse/field/q | β=0; strict enlarged caps from the independent outer ball | C6 norm of β<r_B/2048; same full caps and actual new q_B |
| Inner full geometry/inverse/field/q | map Id; inverse≤K_I/4; reach≥r_s; marked clearance≥c_s; field/q below half enlarged caps | Identical body, roots, source, fluid, inverse, q and markings |
| Pair geometry | gap≥δ, support<44/k, all original CB conditions | gap>2047δ/2048>15δ/16; same legal own-exterior conditions |
| Actual residual and response | 0<e0<e_*/8; θ0≥15η/17>7η/8 | 47e0/64<e1≤q e0; θ1≥35η/68>η/2; same response norm interval |
| Next-use reserves | height reserve<r_B/256, gap reserve>255δ/256, response reserves<1/512 | height reserve<9r_B/2048, gap reserve>(1-9/2048)δ, response reserves<1/512 |

The two actual cavity q charts are additional paid properties:
normalized C1 error<a_n r_n/64 before the step; their zero,
singular-value, annulus, winding and inverse margins are unchanged
during it. These are not exposed housing charts. C_ord's five
tests do not silently acquire or drop a phase-controller assumption.

## Complete per-body finite costs and domains

| Quantity | Outer executed step | Inner executed step | Optional inner release |
|---|---|---|---|
| Physical wall displacement and total variation in Cj | C_B,j a_R | 0 | C_D,j z |
| Ambient inverse and finite regraphs in Cj | Product/inverse partition recurrence, C_B,j a_R | 0; static complete chart constants retained | Same recurrence with actual collar width<r_s/8 and reference composition factors |
| Normal and physical area in Cj | Include displacement derivatives through j+1 and their finite cutoff/atlas costs | 0 | C_D,j z with derivatives through j+1 |
| Curvature, if recorded in Cj | Include displacement derivatives through j+2 | 0 | Same extra derivative cost |
| Full pulled field and scalar q in prescribed fixed norms | Complete inverse, forced collar PDE, coefficient derivatives through required finite higher order (j+6 suffices), C_B,j a_R | 0 | Resolvent plus complete collar estimates C_D,j z |
| Full FF4 and master observer | Exact sphere operator, all angles, finite C_B,j a_R | 0 | C_D,obs z, no normalized source derivative |
| Whole weak inverse | ≤K_B | Static M_D=C_data(1+2/(kg_n t_h*²)), converted cap K_I | ≤4M_D/3 physically; reference cap maintained by its separate resolvent inequality |
| Channels/reach | Outer reach≥r_out | Radius≥ell_min h*/(2k); reach≥r_s, fluid cores≥c_s | Cores>3c_s/4, reach≥3r_s/4 after full normal-map injectivity check |
| Actual q-chart inverse | Outer uses smooth normal/geometric charts and scalar q bounds | ≤2t_h*/a_n at first order; all higher fixed inverses finite; unchanged | Optional C1 allowance preserves transported cavity charts and finite inverse recurrences |
| Residual maximum | Exactly e0; net e1≤q e0, q=sqrt(1-η²/256) | Same unchanged inner field contributes to this actual residual | ≤(1+μ/16)e at its own starting state; not included in main step unless charged |

All geometry remains inside 44/k. The unchanged weak sphere is
45/k and the unchanged observers are 46–54/k and 50–52/k plus
full FF4. Only each body's complete OWN exterior is used after
moving B. Stationary W is used initially on G_C_b*, never inside
the cavity or along an unproved drilled-fluid continuation.
No common-field interval for the moved B is assumed.

The static source construction is initial data, not a physical
preprocessing excursion from an older pair. The reference residual
e0 is measured before ANY motion of the new pair. If the additional
inner branch is executed later, its separate maximum and costs must
be added; this packet does not bury them in the outer estimate.

## Order, quantifiers and finite geometric escape scope

1. Fix k,d and the exact ac6 polynomial and phase point.
2. Keep the selected R7 good b; orient the same polynomial once.
   Determine ell,v,η>0 and all continuum/source/outer constants.
3. Fix e_* with no inner inverse in it.
4. Select one finite even n; build that finite row, route and
   control data with actual deep clearances and protected patches.
5. Select one positive h* meeting ALL finite thresholds.
6. Declare inner caps from the full fixed-h data before qualification.
7. Test the actual pair, execute the actual ordinary rule once,
   and test the actual output with the same constants.

For every fixed j, costs are finite for this SAME n,h* and profile.
There is no h_j, n_j, reselection after qualification or infinite
smallness intersection. A very small η or h* is permitted, with all
corresponding constants retained. No lower bound uniform over b
or upper price uniform over designs is claimed.

The finite screen follows the actual scope of native4137:
the executed outer wall retains no open piece of old B, and an
available fully paid inner branch crosses the selected C_b and
every smaller concentric housing. The full-wall ordinary directions
are operational on both bodies. A fixed-B confined architecture is
not being substituted. This does not prove a macroscopic corridor
out of all possible exclusions or an exact root in the local guard.
Any later deep common-field or migration requirement must remain
separate until actually supplied and paid.

## Reading and provenance

TASK and current PROBLEM/GUIDANCE/PARALLEL24_COMMON/INTERFACE were
read at their controlling current scope. The pinned long-term task
was read through §6, with particular attention to §§3.1–3.3 and
4.1; the finite-escape scope finding GM7c658be79465b3e5 was read
in full. Read snapshots are retained under readings/.

Native4137 statement Part B–C and proof HP1, HP4–HP8 were read in
full; its affine source proof was not relied on. Nativeac6's
profile/witness statement and complete §§5.1–5.4 were read.
Native428's complete input/conclusion statement and carrying
P2/P3/P6 estimates were read. Nativebe's cavity construction
statement and full protected-cap §9 argument were read.
Native9c Part II fixed-domain/collar/scalar-normal mechanisms
were read at their actual carrying sections. Nativeb0's full
stationary-domain statement and nativeed's original-field/source
part were read. Full fetched fact texts are preserved for review;
this ledger does not claim a fresh whole rereading of every
unneeded proof section.

No mathematical computation, subagent, credential access, Goal
operation or external publication was performed. File copying,
hashing and exact GM comparison are administrative checks only.

===== END SOURCE_COST_QUANTIFIER_LEDGER.md =====

===== BEGIN SELF_AUDIT.md =====

# R37 author self-audit

Status: AUTHOR_UNVERIFIED. This is not a verifier verdict.

- Reconstructed the complete R7 source argument internally. The radius
  identity theorem uses the actual complete passive quotient and the
  accepted shallow witness; no deep small-gap expansion appears.
- Kept the shifted-deletion O(s³) term, the nonzero p0 channel, original
  load, full Gram cross terms, physical third coefficient and background.
- Checked every I1–I6 input for native428 on the constant deep family.
  The cavity clearance is b-z1/k, not the old shallow constant.
- Derived the cavity q-chart modulus from the complete H1 lift and
  background estimates plus a fixed homogeneous PDE on protected caps.
  No normal convergence was inferred from H1 alone.
- Fixed all outer prices and e_* before n,h. Only static membership caps
  and optional inner prices use the large full inner inverse.
- Wrote the independent class before asserting occupancy, with exactly
  five native4137 ordinary tests. Exposed phase-chart assumptions were
  neither silently deleted from another class nor silently imported.
- Evaluated the actual post-step response, including new q_B, normal,
  area and solver. Angle≥35η/68, residual>47e0/64 and all reserves pass.
- Derived actual full-wall inner freedom using the complete inverse,
  reference norm conversion, full normal-map injectivity and original
  plane load. Its separate error maximum/cost is not hidden.
- Accounted for derivative orders in normal/area and curvature costs;
  every fixed higher field or inverse-chart seminorm has a finite
  recurrence, with one common n,h*.
- No moved-outer inward continuation, moving-source derivative, invariant
  iteration, macroscopic corridor or exact endpoint is claimed.
- Mathematical checks were written reasoning. No numerical or symbolic
  computation, new actor or fact_submit occurred.

Useful review pressure points: analytic dependence of the physical-area
Poisson kernel in full Yplus; full passive sign/normalization; reuse of
native428's complete complement/lift estimates at the protected deep
cavity; distinction between ordinary and exposed-phase classes; and
the finite scope of the available inner housing release.


===== END SELF_AUDIT.md =====

===== BEGIN predecessors.json =====

[
  "b0d83d237e1e7fff",
  "ac6edaca56e3ddfa",
  "428d11a65fe08077",
  "be009316fe50f7a8",
  "9c6765dbbdd8695f",
  "edce6d1507222d53",
  "4137c40c3effdb9e"
]


===== END predecessors.json =====

===== BEGIN external_refs.json =====

[]


===== END external_refs.json =====

