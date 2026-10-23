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
