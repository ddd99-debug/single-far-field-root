# R2A17 — prescribed physical response with a loss of Gevrey order

Worker stage11r2a; execution_backend: PHAROS; 2026-10-22 UTC.
Status: **AUTHOR_UNVERIFIED. One integrated candidate; no gate.**
The assignment permits a fixed-body theorem. That is the scope here:
the base body does not vary over a Gevrey ball. The theorem applies
to every fixed body satisfying the following physical hypotheses,
and to arbitrary orders 1<s<s_+.

## Independent physical data, supports and profile space

Fix k>0, d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
Fix a legal CB material D in R³: it is nonempty, bounded, open and
path connected; its complete boundary Γ is compact, connected,
embedded, one-sided and C∞; its complete own exterior is connected.
Its actual field U_D=p+s_D is zero on Γ, solves (Δ+k²)U_D=0 in
the complete own exterior, and has outgoing scattered part. The
normal ν points from material into fluid. Set q=∂νU_D and H=div_Γν.

Assume Γ has a real analytic open patch with an actual transverse
zero x_* of q. The distant wall need only be C∞. Fix an analytic
geometric chart X_0:V→Γ on this patch, compactly nested real
coordinate domains V_out⊂⊂V_mid⊂⊂V, and a positive normal collar
thickness. They contain all supports below with positive margins.
The analytic bounds for the actual q, and hence the analytic nature
of its real coordinate inverse, are proved in P.2–P.3; they are not
assumptions about a freely prescribed density.

The smooth real map Q=(Re(q∘X_0),Im(q∘X_0)) is a diffeomorphism
on a neighborhood of the closure of V_mid, after choosing these
nested domains inside its transverse chart. Fix a disk W_+={|z|<R_*}
in its image, with a strictly larger image neighborhood, such that
Z=Q^{-1} maps its closure into V_out with a positive margin. All
singular-value and image margins refer to this actual map. Put
x(z)=X_0(Z(z)), μ(z)=sqrt(det(Dx(z)^T Dx(z))) and dS=μ(z)dz.
Thus q(x(z))=z_1+i z_2 exactly. Fix, before choosing a profile,

    0<a<a_0<a_1<b_1<b_0<b<R_*,
    A={a<|z|<b}, A_0={a_0<|z|<b_0}, A_1={a_1≤|z|≤b_1}.

Their wall preimages are intended when support is stated on Γ.
No change of these annuli during the construction is allowed.

For a function on a real d-dimensional coordinate domain O define

    |f|_{v,r;O}=Σ_{β∈N^d} r^{|β|}/(|β|!)^v
                                      ||∂^β f||_{L∞(O)}.       (S1)

For components, take the sum of their norms. A supported function
has smooth zero extension. Fix 1<s<s_+, a positive profile width
ρ, and a finite bound M≥0. The independent profile ball consists
of every real r∈C∞(Γ) for which

    supp r⊂x(A_1),  |r∘x|_{s,ρ;W_+}≤M,
    ∫_Γ r dS=∫_{W_+} μ(z)r(x(z))dz=0.                         (S2)

This is actual-area compatibility. This class is not defined as the
range of a response operator or as a previously generated image.

Fix also any legal CB material B with closure(D)⊂B and connected
shell B\closure(D), a compact real collar K of the ENTIRE ∂B in
the fluid of D, an outward offset Γ' of Γ strictly inside B, and
η_o>0 so that dist(K,Γ')>2η_o and the entire complex tube
K^C_{η_o}={y+iv:y∈K, |v|≤η_o} has a source-free open enlargement.
Fix σ_o>0 and the whole compact complex quadric region
Q_{σ_o}={ζ∈C³:ζ·ζ=1, |Im ζ|≤σ_o}. The dot is bilinear. Define

    ||v||_X=sup_{K^C_{η_o}}|v|+sup_{Q_{σ_o}}|F_v|,
    v(Rω)=exp(ikR)F_v(ω)/(4πR)+O(R^{-2}).                       (S3)

This is the full complex collar/FF4 norm. No part of either compact
is removed. Cauchy estimates on a smaller real collar give every
fixed whole-∂B value and same-normal derivative seminorm.

The complete outgoing Dirichlet solver on D is E_D; its actual
material-normal derivative is Λ_D. Fixed physical constants include
K_*=||A_D^{-1}|| for the COMPLETE truncated weak problem with its
full outgoing sphere map, finite trace-lift and chart norms, the
reference tube and separation radii, and the finite fixed-body
calculus constants in native fact 91c17995419db195. No complementary
or projected inverse replaces K_*.

## Candidate theorem

For the data above there are positive constants δ_0, ρ_+, c, b, C
and N_0, constructed in P.md before ε is chosen. Constants may
depend on this fixed finite design, s,s_+,ρ, its actual q chart,
all source/observer margins, and the finite phase cover. They are
uniform for r in (S2) after inserting the displayed amplitude factor

    λ=1+2M/δ_0.                                               (S4)

There is one fixed finite list of phases φ_j(z)=κ_j·z, with all
κ_j≠0 and κ_i±κ_j≠0 on overlapping supports. For each r in (S2)
and sign ε_s∈{+1,-1}, P.4 constructs real supported Gevrey-s
amplitudes a_j^{ε_s}, with norms bounded by C sqrt(λ), such that

    K^{ε_s}=Σ_j(a_j^{ε_s})² |∇_Γφ_j|^{-1}(I-e_j⊗e_j),
    e_j=∇_Γφ_j/|∇_Γφ_j|,
    div_Γ(K^{ε_s} Im(conj(q)∇_Γq))=ε_s r.                     (S5)

For each positive integer N form the SINGLE finite carrier and
COMPLETE compensator on the original actual wall:

    h_N^{ε_s}=Σ_j a_j^{ε_s}cos(Nφ_j),
    g_N^{ε_s}=H(h_N^{ε_s})²
                  +2h_N^{ε_s}Re[Λ_D(qh_N^{ε_s})/q].           (S6)

The quotient is evaluated in the fixed nonzero-q annulus and
extended by zero after multiplication. Every mixed carrier term is
included. No diagonal replacement of g_N is made.

Put A=max(1,2/c), L=log(1/ε), and, for 0<ε<e^{-1}, set

    N(ε)=ceil((A L)^s),  t(ε)=sqrt(ε N(ε)),
    ρ_ε^{ε_s}=t h_{N(ε)}^{ε_s}+(t²/2)g_{N(ε)}^{ε_s}.           (S7)

For every requested accuracy η>0 and every 0<α<1/2, P.7 gives an
explicit finite L_* and ε_*=exp(-L_*), using the named constants,
such that EVERY 0<ε≤ε_* gives an actual legal graph D_{ρ_ε^{ε_s}}
and

    ||(U_{D_{ρ_ε^{ε_s}}}-U_D)/ε
                   -ε_s(i/4)E_D[r/conj(q)]||_X ≤ η,            (S8)
    |ρ_ε^{ε_s}∘X_0|_{s_+,ρ_+;V_out}
                           ≤ C_G λ ε^α →0.                    (S9)

The graph vanishes off one fixed compact subset of x(A), so the
original wall is unchanged near x_*. The perturbed actual conormal
has a transverse zero near x_*, proved by the native C6→C1 physical
continuity and the explicit smallness threshold. The whole material,
wall, own exterior and shell connectedness, the fixed positive gap
to B, and all topology are preserved by an ambient isotopy.

More precisely, before choosing L_*, the entire error is bounded by

    C_1 sqrt(λ) ε^{-1/2}N^{1/2}exp(-cN^{1/s})
               +C_2 λ/N+C_3 λ^{3/2}sqrt(ε)N^{13/2},            (S10)

provided N≥N_0 and sqrt(λε)N^{7/2}≤c_T, where c_T>0 is a fixed
actual Taylor-ball constant. The first term uses only an upper
estimate on the actual first variation. No useful lower bound,
monotonicity or chosen subsequence for its size is assumed.

## Scope and attribution

This would be a prescribed-amplitude strengthening at ONE fixed
actual base of the accepted subsequence response in native fact
91c17995419db195. Its repaired full calculus, sign i/4, mixed-phase
remainder and actual forward Taylor ball are reused at that exact
fixed-body scope. Native facts 710f3a7e2925744b and
9c6765dbbdd8695f provide the physical finite analytic-patch example
and the finite-order physical continuity, respectively.

R2A16 candidate 58d4591043c22a62 is not a predecessor fact. The
entire local factorial input needed here is reproved inside P.1–P.3,
specialized to the fixed analytic patch. It includes the nonzero
global H1/2 input and all conormal terms. There is no assertion of
uniformity over a moving base ball, a degenerating neck parameter,
or a collapsing q chart. A perturbed body is of order s_+, so this
is not a same-order self-map. A changing-order iteration would need
new uniform estimates, a fixed final width, actual target costs and
summable geometry. None is supplied here.

The result does not put an actual target in (S2), give a bounded
inverse per unit response, close a second complete zero wall, or
construct two distinct legal CB bodies with identical original-p
full complex FF4 data. The original problem remains unresolved.
# Integrated proof — fixed actual body, arbitrary 1<s<s_+

AUTHOR_UNVERIFIED; R2A17; PHAROS. This proof uses accepted facts only
where a fact_id is printed. All new Gevrey estimates are internal
steps of this one candidate. No statement from the unaccepted R2A16
packet is used as a premise.

## P.0. Verified physical inputs and dependency boundary

Native fact 91c17995419db195, repaired proof §§4–8, supplies on the
fixed body the complete outgoing weak inverse, full observation
map, exact compensated second jet, fixed-body operator calculus,
finite mixed-phase O(N^{-2}) remainder and cubic actual-forward
remainder. In particular its repaired §6d uses phases linear in the
ACTUAL q chart; §6e includes every sum and difference of the real
cosines, the full incoming/outgoing smoothing difference and the
whole observation-test family. We use these established estimates
with their explicit finite C8 amplitude dependence. We do not use
the unsupported old N37 P5 or infer a moving-body bound from them.

Native fact 9c6765dbbdd8695f, Part II, supplies the complete fixed
weak formulation and its C6→C1 actual scalar-conormal continuity.
Native fact 710f3a7e2925744b supplies a lawful finite example with
the required transverse zero on an exactly unchanged spherical
patch, once its physical ε and then a strictly positive h have
been fixed. The argument below otherwise applies to any fixed
legal body satisfying S.md. No estimate is uniform as h→0.

We first reconstruct local boundary estimates from the actual PDE,
including their factorial constants. This is the scalar Dirichlet
recurrence behind Murthy's 1961 method, not an invocation of an
unverified uniform regularity theorem. The complete calculation is
given because its nonhomogeneous version is essential for g_N.

## P.1. Quantitative real calculus and fixed cutoffs

For any v≥1, the norm (S1) is an algebra norm. In the Leibniz term
with β+γ=α, n=|α|, j=|β|, its normalized coefficient satisfies

    binom(α,β)(j!)^v((n-j)!)^v/(n!)^v
                           ≤binom(n,j)^{1-v}≤1.                (1.1)

Summing over β,γ proves |fg|_{v,r}≤|f|_{v,r}|g|_{v,r}.
The component-sum matrix norm is also submultiplicative.
Define the finite number

    D_l(v,θ)=sup_{n≥0} θ^n((n+l)!/n!)^v, 0<θ<1.                (1.2)

For a derivative β of fixed order l,

    |∂^β f|_{v,θr}≤r^{-l}D_l(v,θ)|f|_{v,r}.                  (1.3)

The factorial ratio in (1.2) is a fixed polynomial to power v,
so the supremum is finite. This is a whole-norm estimate, not a
truncation at some derivative order.

We give a finite recipe for every width used below. Say that f has
pair (A,B) at order v if ||D^n f||≤A B^n(n!)^v for all n≥0,
using l1 norms on finite-dimensional inputs/outputs. A summed norm
bound A at width r gives the pair (A,r^{-1}). Conversely in d
variables a pair gives

    |f|_{v,r}≤A(1-Br)^{-d}, 0<r<1/B.                          (1.4)

Indeed there are binom(n+d-1,d-1) coordinate multi-indices of order
n. Enlarge component constants once if needed. Valid pair recipes
are

    sum:        (ΣA_i,max B_i),
    product:    (A_1A_2,B_1+B_2),
    derivative: (A B D_1(v,1/2),2B).                           (1.5)

For composition, if F has pair (A,B) on the range neighborhood of G,
and G has pair (H,C), a valid pair for F∘G is

    Comp((A,B),(H,C))=(2A,2C(1+2BH)).                          (1.6)

Here is a proof, including the factorial issue. For positive
j_1+...+j_k=n, one has k!Πj_i!≤n!. To verify it, merging two
entries a,b≥2 into a+b-1,1 increases their factorial product;
then k!(n-k+1)!≤n! follows from binom(n,k-1)≥k. In the partition
form of Faà di Bruno the normalized Gevrey coefficient is the
analytic majorant coefficient times
[k!Π(j!)^{m_j}/n!]^{v-1}≤1. Consequently the normalized derivative
series of F∘G is dominated by

    A/[1-BH C t/(1-Ct)].

On |t|≤[2C(1+2BH)]^{-1} its modulus is at most 2A; its Taylor
coefficients give (1.6). This scalar analytic series only majorizes
real jets. It does not assert analytic continuation for v>1.
Crucially the output growth constant in (1.6) is independent of A.
Thus an N-dependent amplitude A_N does not shrink the output width.

An analytic scalar function bounded by M on a complex R-neighborhood
of its real range has pair (M,R^{-1}) at every order v≥1. For a
positive denominator ≥a use reciprocal pair (2/a,2/a); for a square
root on [a,A_0] use (sqrt(A_0+a/2),2/a). Matrix inverses are adjugate
polynomials followed by this reciprocal rule, with the determinant
lower bound retained. For complex reciprocal use disks of radius
a/2 when its argument has modulus at least a. These rules pay every
algebraic and chart operation below.

Fixed Gevrey-s cutoffs exist at a calculable positive width on each
of the prescribed separated real sets. For completeness set
β=1/(s-1) and b(t)=exp(-t^{-β}) for t>0, b(t)=0 for t≤0. On a
complex disk |z-t|≤δt, choose δ=min(1/4,1/(8β)); the branch of
z^{-β} positive on the real axis has
Re(z^{-β})≥c_β t^{-β}, with for example
c_β=(1+δ)^{-β}/2>0. Cauchy and maximization in y=t^{-β} give

    |b^{(n)}(t)|≤n!(δt)^{-n}exp(-c_β t^{-β})
       ≤[δ^{-1}(c_ββ)^{-1/β}]^n(n!)^{1+1/β}.                 (1.7)

The derivative limits at zero vanish. Products of translates and
rescalings give compact bumps; the transition
b(t-a)/(b(t-a)+b(a'-t)) on [a,a'] is zero/one at its endpoints
with flat jets. The positive denominator on this compact interval
is paid by (1.6). Finite products, finite sums and analytic coordinate
changes give cutoffs and partitions on the compact annuli. Each has
a pair by (1.5)–(1.7); use width 1/(2B), reduced by one quarter of
its stated support margin if needed. All later cutoffs are chosen
this way, before N or the profile. Their deterioration as s↓1 is
retained in these constants.

## P.2. Actual local Dirichlet factorial estimate

Use an analytic fluid-side flattening

    F(z,t)=X_0(z)+tν(X_0(z)), t≥0,
    J=DF, j=det J>0, a=J^{-1}J^{-T},
    L u=Σ a^{ij}∂_{ij}u+Σ b^j∂_j u+k²u,
    b^j=j^{-1}Σ_i ∂_i(j a^{ij}).                              (2.1)

This is exactly the pulled Helmholtz equation. Analytic geometry,
its positive Jacobian, (1.5)–(1.6), and one derivative yield numbers
H,A≥1 and 0<λ_0≤Λ_0 with

    |D^α c_γ|≤H A^{|α|}(|α|!)^v, |γ|≤2,
    λ_0 I≤a≤Λ_0 I,                                          (2.2)

for v=1, and hence for v=s_+. All coefficients, including their
normal derivatives, are included. There are at most ten coefficients
after combining mixed derivatives. These constants depend only on
the analytic chart/collar and k, not on a solution or N.

We establish a Dirichlet entrance estimate whose constant is
independent of derivative order. For a frozen SPD matrix a_0,
the change x=a_0^{1/2}y followed by a rotation makes the boundary
plane flat and the operator Δ. Odd extension of a zero-trace H²
function across that plane is H². Fourier transformation gives

    ||D²v||_2≤λ_0^{-1}||a_0:D²v||_2.                         (2.3)

Let E_1 bound the first leading-coefficient derivatives, E_b the
first-order coefficient sum, and E_c=k². Choose a common small
half-ball radius R_0≤1, below every chart/collar margin divided by
eight, with

    λ_0^{-1}(3E_1R_0+2E_bR_0+4E_cR_0²)≤1/4.                 (2.4)

For example the additional bound
R_0≤λ_0/[1000(1+E_1+E_b+E_c)] suffices. For a function supported
in this half ball, tangential-line Poincaré gives
||Dv||_2≤2R_0||D²v||_2 and ||v||_2≤4R_0²||D²v||_2.
Freeze the leading coefficient at the center and absorb the
coefficient difference and lower terms using (2.4). A cutoff
with its first two derivatives bounded at scale h gives, for
zero flat trace, 0<r, r+h≤R_0 and 0<h≤r,

    ||D²v||_{L²(B_r^+)}≤C_D[||Lv||_{L²(B_{r+h}^+)}
          +h^{-1}||Dv||_{L²(B_{r+h}^+)}
          +h^{-2}||v||_{L²(B_{r+h}^+)}].                      (2.5)

One can take C_D=10^6(1+λ_0^{-1})(1+Λ_0+E_b+E_c)(1+C_χ)²,
where C_χ bounds the fixed cutoff profile through order two.
Finite tangential difference quotients of the weak equation,
tested against their opposite quotients, justify the H² entrance
for H¹ solutions; the coefficient commutator is bounded by E_1
and the leading gradient term absorbs it by Cauchy's inequality.
Solving the equation for ∂_{tt} supplies the remaining derivative.
This is also the finite-order argument in native9c II.2. On fixed
nested half balls it gives

    ||u||_{H²(B_R^+)}≤C_st(||u||_{H¹(B_{2R}^+)}
                                  +||Lu||_{L²(B_{2R}^+)}),     (2.6)

with C_st a fixed multiple of C_D(1+R^{-2}). Finite iteration first
gives local smoothness for smooth coefficients/forcing; no all-order
constant is assumed at this stage.

Here is the full all-order step. Fix R≤R_0/2 within all larger
domains and suppose Lu=F, u=0 on the flat face, and

    ||D^α F||_{L²(B_R^+)}≤J_F A_F^{|α|}(|α|!)^v,
    E=||u||_{H²(B_R^+)}<∞, A_F≥1.                             (2.7)

Let d_m(r) be the largest L² norm of an order m+2 derivative with
at most two normal indices; set d_{-1} to the largest first
derivative norm and d_{-2}=||u||_2. Write [m!]=1 for m<0 and put

    N_m=sup_{R/2≤r<R}(R-r)^{m+2}d_m(r)/[m!]^v.                (2.8)

The starting N_{-2},N_{-1},N_0 are ≤E. For m≥1 apply (2.5)
to each tangential derivative D_z^αu, |α|=m, with
h=(R-r)/(m+1). The EXACT commutator is

    L D_z^αu=D_z^αF
       -Σ_{|γ|≤2}Σ_{0<β≤α}binom(α,β)
                         (D_z^β c_γ)D_z^{α-β}D^γu.           (2.9)

Every differentiated function still has zero trace. With l=2-|γ|,
its u derivative is counted by d_{m-j-l}, j=|β|. Vandermonde
sums the binomial coefficients of that order to binom(m,j).
Consequently

 d_m(r)≤C_D[J_F A_F^m(m!)^v+h^{-1}d_{m-1}(r+h)
       +h^{-2}d_{m-2}(r+h)
       +10H Σ_{j=1}^m binom(m,j)A^j(j!)^v
                               Σ_{l=0}^2d_{m-j-l}(r+h)].      (2.10)

For the weighted estimate, (R-r)/(R-r-h)=(m+1)/m has powers
through m+2 at most 8. The cutoff factorial factors are bounded
by 2 and 9, respectively, for all v≥1, including the negative
indices. For the commutator the factorial factor is

    binom(m,j)(j!)^v[(m-j-l)!]^v/(m!)^v≤1.                    (2.11)

Its remaining radius factor is at most R^{j+l}. As A≥1, regrouping
i=j+l and allowing three representations per i gives

    N_m≤C_5[J_F R² y^m+N_{m-1}+N_{m-2}
                                +Σ_{i=1}^{m+2}x^i N_{m-i}],  (2.12)
    C_5=10^6 C_D(1+H), x=AR, y=A_FR.

Choose

    L_T=16(1+C_5)(1+x+y),
    M_T=L_T² max(1,4C_5)(E+J_F).                              (2.13)

The initial indices satisfy N_m≤M_T L_T^m. Substitution of this
bound for the smaller indices in (2.12), divided by M_T L_T^m,
is at most

    C_5 J_F R²/M_T+C_5(L_T^{-1}+L_T^{-2})
                        +C_5(x/L_T)/(1-x/L_T)<1.              (2.14)

Here y≤L_T and R≤1; each of the three displayed contributions is
less than 1/4 after the choices above. This proves the induction.
In particular on B_{R/2}^+ all derivatives with at most two normal
indices satisfy a bound M_T(2L_T/R)^n(n!)^v. The case E+J_F=0
means u=0 and can be removed before dividing.

All higher normal derivatives must still be accounted for. Divide
the equation by a^{33}≥λ_0 and write

    ∂_{tt}u=G+Σ_{|γ|≤2,γ_3≤1}c^N_γ D^γu.                    (2.15)

The recipes (1.5)–(1.6) give coefficient pairs (H_N,A_N) and
forcing bounds (J_G,A_G), with J_G≤C_N J_F and growth constants
independent of E,J_F. Take

    B=max(1,2L_T/R,2A_N,A_G),
    τ=max(2,80H_N), H_U=max(M_T,4J_G,E).                       (2.16)

Enlarge H_N to cover the finite coefficient list. Induct first on
total order n and then on the number j of normal derivatives at
that order to prove

    ||D_z^α∂_t^j u||_{L²(B_{R/2}^+)}
                  ≤H_U B^n(n!)^v τ^j, n=|α|+j.              (2.17)

The first three j values were proved above. Differentiate (2.15)
by (α,j-2). The β=0, |γ|=2 terms have the same total order and
at most j-1 normal indices; every other u term has lower total
order. With r=|β|, its normalized coefficient sum is bounded by

    (10H_N/τ)Σ_{r≥0}(A_N/B)^r≤20H_N/τ≤1/4.                  (2.18)

This uses binom(n-2,r), (2.11), B≥1, and the factor
τ^{γ_3-2-β_3}≤τ^{-1}. The forcing ratio is ≤J_G/H_U≤1/4.
Thus the induction closes, retaining every normal coefficient
derivative.

Set D_U=Bτ. Fixed half-ball H²→L∞ and trace estimates for D^αu
on B_{R/4}^+ give

    ||D^αu||_∞≤C_S R^{-3/2}H_U D_U^{n+2}((n+2)!)^v.           (2.19)

For example a fixed two-term reflection extension matching value
and first normal derivative provides the H² extension; a fixed
interior cutoff and the Fourier H² inequality supply C_S. These
operations are applied to D^αu as a function, so C_S is independent
of α. Scaling to radius R puts the lower derivatives in a bound
by R^{-3/2} times their unscaled norms, because R≤1. A valid
pointwise pair for u is therefore

    (A_U,B_U)=(C_S R^{-3/2}H_U D_U²D_2(v,1/2),2D_U).           (2.20)

Its amplitude is linear in E+J_F; its growth constant depends only
on the coefficient pairs, A_F, v, R and the fixed finite entrance
constants. In particular high input amplitude does not reduce the
width 1/(2B_U). A finite fixed cover uses the smallest R and largest
constants; the cover does not vary with the trace or N.

## P.3. Full q, complete kernels, nonhomogeneous Λ and q coordinates

On Ω=B_{R_out}\closure(D), let K_*=||A_D^{-1}|| be the norm of
the complete zero-inner-trace weak inverse, including ALL modes
of the outgoing sphere operator. Native91c §4 and native9c II.1
give

    ||U_D||_{H¹(Ω)}≤K_*||ℓ_p||.                              (3.1)

For a complete wall trace b, take a fixed H^{1/2}→H¹ lift of
norm C_L, supported away from the outer sphere. Subtract it and
solve the full zero-trace equation. If M_A=||A_D||, this proves

    ||E_D b||_{H¹(Ω)}≤C_E||b||_{H^{1/2}(Γ)},
    C_E=C_L(1+K_* M_A).                                       (3.2)

The norm on H^{1/2}(Γ) is a fixed complete-wall Sobolev norm; the
finite trace norm equivalences belong to the data. No high global
Gevrey assumption on b is made.

Apply P.2 at v=1 to U_D∘F with zero forcing and its actual starting
norm from (2.6),(3.1). The exact material conormal at the wall is

    q∘X_0=sqrt(a^{33})∂_t(U_D∘F)|_{t=0}.                     (3.3)

It has an analytic derivative pair (A_Q,B_Q), with amplitude
containing K_*||ℓ_p||. Normal and curvature coefficients have
analytic pairs from (2.1). No global analytic wall is required.
Run this zero-data estimate on V_mid using its positive margin in
V; the pair (A_Q,B_Q) is therefore valid on V_mid. The later
nonhomogeneous estimate instead uses V_mid as input and V_out
as output. These are two fixed nested choices of the same local
estimate, not an enlargement of an already obtained output domain.

For later use take ANY v≥1 and a complete trace whose local pullback
b_0=b∘X_0 has finite |b_0|_{v,r_b;V_mid}. On each local half ball
subtract the normal-constant lift l(z,t)=b_0(z) from E_Db∘F.
The difference u has zero flat trace and forcing

    F_b=-Σ_{a,c≤2}a^{ac}∂_{ac}b_0
                       -Σ_{a≤2}b^a∂_a b_0-k²b_0.            (3.4)

The coefficients retain all their t dependence. Put
r_F=min(r_b/2,r_c), where r_c is a fixed positive coefficient
norm width. Formula (1.3) through two derivatives gives

    |F_b|_{v,r_F}≤C_F |b_0|_{v,r_b},
    C_F=H_c[1+2r_b^{-1}D_1(v,r_F/r_b)
                           +4r_b^{-2}D_2(v,r_F/r_b)],         (3.5)

enlarging H_c for the coefficient sum and fixed volume. Thus (2.7)
holds with J_F=C_F|b_0| and A_F=max(1,r_F^{-1}). Also (2.6),(3.2)
give

    E≤C_st[C_pull C_E||b||_{H^{1/2}(Γ)}
                            +(C_{b1}+C_F)|b_0|_{v,r_b}],     (3.6)

where C_{b1} bounds the local H¹ lift from this same norm.
The full physical normal formula, before any coordinate simplification,
is

    (Λ_Db)∘X_0=sqrt(a^{33})∂_tu|_{t=0}
                   +Σ_{a≤2}a^{3a}/sqrt(a^{33})∂_a b_0.       (3.7)

For the orthogonal normal collar (2.1) the last coefficients vanish
at t=0. Keeping them in the bound also proves the same formula in
a nonorthogonal flattening. They have not been omitted by treating
the data as zero. Apply (2.20), one derivative, and (1.5)–(1.6).
This constructs a growth constant B_Λ(v,r_b) and a linear amplitude
constant C_Λ(v,r_b), independent of b, such that, with
r_Λ=1/(2B_Λ),

    |(Λ_Db)∘X_0|_{v,r_Λ;V_out}
       ≤C_Λ[|b_0|_{v,r_b;V_mid}
                                  +C_E||b||_{H^{1/2}(Γ)}].   (3.8)

This estimates the actual full outgoing map, including responses
to trace data away from the analytic patch. Such responses have
locally homogeneous zero trace and their nonzero starting norm is
paid in (3.6). No C∞ smoothing-to-Gevrey implication is used.

Now let o range over an open enlargement of the entire complex
observation tube, with real wall clearance ℓ>0 and |Im o|≤b_o<ℓ/2.
The chosen margins permit one such enlargement without changing X.
For real y on the complete wall and its small source collar,
Re[(y-o)·(y-o)]≥ℓ²-b_o²>0. The principal square root in Φ_k(y-o)
is therefore fixed. An ambient y polydisk of radius
r_y=ℓ/(16sqrt(3)) gives, uniformly in o,

    |D_y^βΦ_k(y-o)|≤S_Φ β!r_y^{-|β|},
    S_Φ=exp(k(b_o+ℓ/16))/(2πℓ).                              (3.9)

A finite C¹→H^{1/2}(Γ) norm C_Γ bounds the full trace load by
C_Γ S_Φ(1+3/r_y), irrespective of distant wall analyticity.
The actual function

    G_D(o,y)=Φ_k(y-o)-E_D[Φ_k(·-o)|_Γ](y)                      (3.10)

solves the homogeneous local Helmholtz equation and has zero
wall trace. Its local H¹ norm is at most its explicit free-field
norm plus C_E times this complete trace norm. Apply P.2 at v=1
and (3.3). The actual Poisson kernel P_D(o,y)=∂_{ν_y}G_D(o,y)
has one analytic source pair, uniformly over the whole enlargement.

For ζ on a compact open enlargement of Q_{σ_o}, the test plane
exp(-ikζ·y) has full sphere load bounded, for example, by

    C_R(1+||T_{R_out}||)(1+kZ_max)² exp(kR_out Z_max),          (3.11)

where Z_max bounds |ζ| there and C_R includes the finite sphere
trace norms. Its full zero-wall total field has H¹ norm at most
K_* times (3.11). The same zero-trace analytic estimate gives a
uniform source pair for its actual conormal K_D(ζ,y).
Native91c §7, using the material-outward normal and outgoing
bilinear transpose, gives exactly

    E_Db(o)=∫_ΓP_D(o,y)b(y)dS_y,
    F_{E_Db}(ζ)=∫_ΓK_D(ζ,y)b(y)dS_y.                           (3.12)

There is no conjugation and no extra 4π in the second identity.
The bounded full solver preserves holomorphic observer dependence;
(3.9)–(3.11) on the enlargement and Cauchy give all observer
derivatives with β!η^{-|β|} at their fixed margins. Thus the source
pairs are uniform on the ENTIRE complex sets defining X, not just
at finitely many observation points or angles.

Finally pay the actual real inverse and area. On a slightly larger
image neighborhood of closure(W_+), let σ_Q>0 bound below the
smallest singular value of DQ, and let L_Q=max(1,sqrt(2)/σ_Q)
bound its inverse in l1 norm. The smooth inverse Z already exists
by the specified transverse chart. For its derivatives, isolating
DQ D^nZ in Q(Z(w))=w and using (1.6)'s partition inequality gives
the positive scalar majorant

    g=L_Q t+L_Q A_Q(B_Qg)²/(1-B_Qg).                          (3.13)

Let μ_Q=L_Q A_Q B_Q, a_Q=min(1/4,1/[16(1+μ_Q)]), and
r_Z=a_Q/(2B_QL_Q). With x=B_Qg and T=B_QL_Qt, the equation is
x=T+μ_Qx²/(1-x). On |x|≤a_Q, |T|≤a_Q/2 its right side maps
strictly into that disk and has derivative ≤4μ_Qa_Q≤1/4.
Iteration from zero proves convergence of this scalar majorant,
and Cauchy gives

    ||D^nZ||≤(a_Q/B_Q)r_Z^{-n}n!, n≥1.                        (3.14)

Enlarge the amplitude to include sup|Z|. This is a quantitative
analytic inverse bound. The same jet proof with (n!)^v would give
a real Gevrey inverse, without any complex continuation assertion.
Here v=1 has been proved from the actual PDE.

Apply (1.5)–(1.6) to x=X_0∘Z, its differential, the actual metric,
μ=sqrt(det(Dx^TDx)), and μ^{-1}, using their fixed positive metric
and determinant bounds. They all have pairs at a positive fixed
width. Compose the complete source kernels with Z by (1.6);
their source growth constants stay independent of observer amplitude.
Multiplication by μ and q is then paid by (1.5).

On a protected nonzero-q annulus the multipliers 1/q and 1/conj(q)
have analytic pairs. In q coordinates their derivatives obey
(2/a)(8/a)^n n! on a slightly enlarged annulus with |q|≥a; in
X_0 coordinates use the inverse/reciprocal recipes and the actual
positive q lower bound there. To obtain globally defined supported
multipliers, multiply by a fixed Gevrey-s cutoff equal to one near
the carrier support and zero near every q zero. This step incurs
one additional, recorded minimum of widths. It never divides at x_*.

Every width in P.2–P.3 is now a finite expression in the actual
coefficient pairs, R, the trace-input width, and the real image and
annulus margins. Every field amplitude retains K_* or C_E. No
unknown all-order solution norm has been inserted among the data.

## P.4. Exact finite Gevrey-s carrier for every compatible profile

All operations in this section are on the actual wall with its
actual metric and area. We give the construction to verify its
Gevrey bounds; the identity and finite phase mechanism agree with
native91c §§1–3. Write z=R exp(iθ), with θ periodic, and set

    J_q=Im(conj(q)∇_Γq),
    J_q^flat=R²dθ, w_c=μ^{-1}∂_θ,
    P_J=I-J_q⊗J_q/|J_q|²,
    S_0=(w_c⊗w_c)/(w_c·J_q)+P_J.                             (4.1)

Here w_c·J_q=R²/μ>0. If v·S_0v=0, then v is parallel to J_q
and orthogonal to w_c, forcing v=0; thus S_0 is positive definite.
It obeys S_0J_q=w_c. Fix a Gevrey-s radial cutoff χ, supported
compactly in (a,b) and equal to one near [a_0,b_0]. Put K_0=χ²S_0.
The coordinate divergence formula

    div_Γ V=(μR)^{-1}[∂_R(μR V^R)+∂_θ(μR V^θ)]               (4.2)

gives div_Γ(K_0J_q)=0 exactly. This uses the actual winding of q;
θ is not a single-valued real phase on the annulus.

We next give the complete compact divergence lift. Choose once a
real Gevrey-s function η_0 supported in (a_1,b_1), of integral one.
For the target r define

    f(R,θ)=μ(R,θ)R r(x(R,θ)),
    A_r(θ)=∫_{a_0}^{b_0}f(v,θ)dv,
    B_r(θ)=∫_0^θ A_r(w)dw,
    V_r^R=(μR)^{-1}∫_{a_0}^R[f(v,θ)-η_0(v)A_r(θ)]dv,
    V_r^θ=(μR)^{-1}η_0(R)B_r(θ).                              (4.3)

The actual-area condition says ∫_0^{2π}A_r=0, so B_r and all its
derivatives are periodic. Below a_1 both V components vanish;
above b_1 the radial integral is A_r-A_r=0 and η_0=0. The flat
jets of the input at its support edges show that zero extension
is smooth. Direct differentiation of (4.3) in (4.2) gives
div_ΓV_r=r. Define the symmetric tensor

    L_r=(V_r⊗J_q+J_q⊗V_r)/|J_q|²
                    -(V_r·J_q)J_q⊗J_q/|J_q|⁴.                (4.4)

Then L_rJ_q=V_r, supp L_r⊂A_1, and div_Γ(L_rJ_q)=r.

These formulas preserve Gevrey-s with an explicit fixed width loss.
To see the derivative budget, use finitely many analytic polar
charts on the closed annulus; the overlap identifications are
periodic translations. Cartesian-to-polar and polar-to-Cartesian
derivatives are paid by (1.6) at their fixed positive radial
margins. Differentiating the fixed radial integral in θ passes
under it; one or more R derivatives evaluate derivatives of its
integrand of strictly lower total order. Its zeroth derivative is
bounded by the interval length times the input supremum. For B_r,
the zeroth derivative costs 2π and its n-th θ derivative for n≥1
is A_r^{(n-1)}. Thus both integrations have derivative pairs
linear in the original amplitude, with fixed growth constants
(replace B by max(1,B)). Multiplication, the positive μR division,
and (4.4) use (1.5)–(1.6). This constructs constants A_L,B_L and
a finite C0 bound C_{L0} such that

    L_r has order-s pair (A_L |r∘x|_{s,ρ},B_L),
    ||L_r||_{C0}≤C_{L0}||r||_{C0}.                            (4.5)

No loss grows with N. No fixed reference-area mean has replaced
the exact condition in (S2).

Now choose the finite phase cover using only S_0 and the actual
metric. At one point take three unit vectors with angles 0,2π/3,
4π/3 and apply S_0^{1/2} to them. Their three rank-one tensors
form a basis of real symmetric two-dimensional tensors, and S_0
is a strictly positive combination of them. Choose three constant
covectors ξ in the actual Cartesian z coordinates so that their
metric gradients at that point are the quarter-turns of these
vectors. The tensors

    Q_ξ=|∇_Γ(ξ·z)|^{-1}(I-e_ξ⊗e_ξ)                           (4.6)

remain a basis on a small neighborhood, with strictly positive
coefficients for S_0. A finite family of such relatively compact
neighborhoods covers supp χ. Its tensor-basis matrices, inverses,
and coefficient lower margins are fixed analytic data. Choose a
Gevrey-s squared partition ζ_l, with Σ_lζ_l²=1 near supp χ and
each ζ_l compactly supported in its neighborhood. For example
divide a finite collection of Gevrey bumps by the positive square
root of their squared sum on a slightly larger covered set, then
use a Gevrey cutoff supported there. The denominator lower bound
and (1.6) explicitly pay this construction.

Choose δ_0>0, from the finitely many basis-coefficient margins and
C_{L0}, so that if ||r'||_{C0}≤δ_0, every coefficient c_{lj} of
S_0±L_{r'} in those bases is at least half its baseline positive
minimum. For instance divide each baseline minimum by twice the
C0 norm of its linear coefficient map r'↦coefficient(L_{r'}),
and take the minimum; also impose the analogous S_0 eigenvalue
margin on A_1. These are explicit finite fixed-body numbers.

With λ=1+2M/δ_0, put r'=r/λ. Then
|r'∘x|_{s,ρ}≤δ_0/2, so this coefficient condition holds uniformly.
The amplitude lists

    a_{lj}^{±}=sqrt(λ)χζ_l sqrt(c_{lj}^{±})                    (4.7)

give exactly K^{±}=λK_0±L_r because χ=1 on supp L_r.
The square roots are taken at a strictly positive coefficient
margin. They are not square roots of arbitrary functions vanishing
at a support edge. The χζ_l factors alone implement that edge.
The real calculus above and (4.5), uniformly for r', show that
the normalized amplitudes a_{lj}^{±}/sqrt(λ) have one common
order-s pair (A_a,B_a) after zero extension in z. This pair is
independent of r,M and N; its constants depend on δ_0,ρ,s and
the fixed phase cover. All profile amplitude dependence is now
displayed in sqrt(λ).

Finally scale the finitely many ξ_j successively by positive
c_j so that

    min|∇_Γ(c_j ξ_j·z)|>
                              2max_{i<j}max|∇_Γ(c_i ξ_i·z)|.  (4.8)

The minima/maxima are on one fixed compact neighborhood of all
supports. Replace each associated amplitude by sqrt(c_j) times
itself. Since Q_{c_jξ_j}=Q_{ξ_j}/c_j, the tensor identity is
unchanged. The reverse triangle inequality proves that every
sum/difference phase on an overlap, and every doubled phase, is
noncritical. We now write κ_j=c_jξ_j and φ_j=κ_j·z. The positive
numbers κ_min=min|κ_j| and κ_mix=min|±κ_i±κ_j|, including doubled
single phases, are fixed before N. Their finite rescalings are
included in (A_a,B_a). This completes (S5) at Gevrey-s scope.

## P.5. First-variation decay and the ENTIRE compensator norm

Let W_N^{±}=-E_D[qh_N^{±}]. By (3.12), each near-field or FF4
value is a sum of integrals in the actual q coordinates of

    μ(z) q(z) a_j^{±}(z) k(z) exp(±iNκ_j·z),                  (5.1)

with the cosine factors 1/2 understood. Here k is the corresponding
complete kernel. P.3 and P.4 give one bound
C_A sqrt(λ)B_A^m(m!)^s for all order-m derivatives of the supported
amplitude, uniformly over both entire observation compacts and
both signs. Enlarge B_A for unit directional derivatives in the
l1 convention. Integrate by parts m times along κ_j/|κ_j|.
There is no boundary term because the amplitudes have compact
smooth zero extension. The result is bounded by

    C_1 sqrt(λ)[B_A/(Nκ_min)]^m(m!)^s.                        (5.2)

For x=(Nκ_min/(2B_A))^{1/s}≥2 take m=floor x. Since m!≤m^m,
the bracketed derivative bound is ≤2^{-m}≤exp(-x log(2)/2).
Therefore, for N≥N_0 with N_0 enlarged if necessary,

    ||W_N^{±}||_X≤C_1 sqrt(λ)exp(-cN^{1/s}),
    c=(log2)/2[κ_min/(2B_A)]^{1/s}>0.                         (5.3)

This estimate has been proved for the actual full kernels, using
their actual nonzero global starting norms. It is not an assertion
that any smooth kernel has Gevrey Fourier decay.

Next set v=s_+ and p_+=1/s_+. Choose

    r_h=min(1,(2B_a)^{-1},ρ,η_ann/8)>0,                       (5.4)

where η_ann is a fixed positive margin around all amplitude
supports. The normalized amplitudes have bounded order-v norm at
r_h because v>s. For x≥0,

    Σ_{n≥0}x^n/(n!)^v≤exp(v x^{1/v}).                         (5.5)

Indeed the left side is the sum of v-th powers of the nonnegative
terms x^{n/v}/n!, and their l^v norm is at most their l¹ norm.
The multi-index sum for exp(iNκ·z) is bounded by the left side
with x=r_hN||κ||_1. The algebra estimate therefore gives

    |h_N^{±}|_{v,r_h;q-chart}
                 ≤C_a sqrt(λ)exp(bN^{p_+}),
    b=v max_j(r_h||κ_j||_1)^{1/v}.                            (5.6)

The amplitudes are extended by zero on the entire coordinate
plane; hence this norm controls the complete supported trace.

Pay the physical chart conversion before applying Λ_D. In (1.6)
use outer pair (C_a sqrt(λ)e^{bN^{p_+}},r_h^{-1}) and the fixed
inner pair (A_Q,B_Q) for Q on V_mid. The output growth constant
B_h=2B_Q(1+2A_Q/r_h) is INDEPENDENT of N. Choose

    r_in=min((2B_h)^{-1},r_q,r_c)>0,                           (5.7)

where r_q is a positive summed-norm width for q∘X_0 and r_c a
fixed coefficient width. Composition and multiplication give

    |(qh_N^{±})∘X_0|_{v,r_in;V_mid}
                           ≤C_b sqrt(λ)e^{bN^{p_+}}.          (5.8)

The map Q is injective on this neighborhood, so this formula has
exactly the prescribed physical support. There are no additional
preimages of the amplitude support elsewhere in the chart.

The global term in the nonhomogeneous estimate is essential.
The trace qh_N is zero outside the one fixed supported chart, and
(S1) bounds its C¹ norm by (1+2/r_in) times (5.8). A fixed finite
chart/area constant C_tr consequently gives

    ||qh_N^{±}||_{H^{1/2}(Γ)}
          ≤C_tr(1+2/r_in)C_b sqrt(λ)e^{bN^{p_+}}.              (5.9)

Apply (3.8) with input width r_in and order v=s_+. It gives the
explicit output width r_Λ(v,r_in) from (2.13)–(2.20),(3.5)–(3.8)
and bound

    |(Λ_D(qh_N^{±}))∘X_0|_{v,r_Λ;V_out}
      ≤C_Λ C_b[1+C_E C_tr(1+2/r_in)]sqrt(λ)e^{bN^{p_+}}.      (5.10)

This uses the full outgoing operator at the highly oscillatory
input; its high norm has been explicitly paid.

Fix the supported multiplier m_q=ω/q from the end of P.3, where
ω=1 on a neighborhood of every amplitude support. Let r_m,C_m
be its order-v norm width and bound after the cutoff, reciprocal
and physical-chart operations. Let r_H,C_H be those of H. Define
the final, N-independent positive output width by

    ρ_+=(1/2)min(r_in,r_Λ,r_m,r_H,1).                          (5.11)

On this width the whole-norm algebra bound, (5.6) after physical
composition, and (5.10) prove

    |h_N^{±}∘X_0|_{v,ρ_+}≤C_h sqrt(λ)e^{bN^{p_+}},
    |g_N^{±}∘X_0|_{v,ρ_+}≤C_g λe^{2bN^{p_+}}.               (5.12)

Specifically g_N=Hh_N²+2h_N Re(m_qΛ_D(qh_N)); its second term
uses the product of the first bound and (5.10), and its first uses
the square of the first bound. Real part does not increase any
derivative bound. All cross terms in h_N² and h_NΛ_D(qh_N) remain.
The smooth zero extension has these same bounds because h_N and
all its derivatives vanish at the boundary of its fixed support.

Here is the complete width-loss list, in construction order:
the polar changes/divergence integrations/positive coefficients/
cutoffs produce (A_a,B_a) and r_h; q-chart to physical-chart
composition produces B_h; multiplication by q takes r_in;
the local DtN input loses r_in to r_F≤r_in/2 in (3.5) and then
to r_Λ by the actual factorial recursion; annular division and its
cutoff produce r_m; the final products use their common minimum
in (5.11). No successive application or limiting derivative order
causes an uncounted width loss. In particular no finite C^j bound
is being substituted for (5.12).

## P.6. Complete physical second response and nonlinear remainder

For the TOTAL h_N and g_N of (S6), native91c §5 gives exactly

    W_N=-E_D[qh_N],
    Z_N=DO(0)g_N+D²O(0)[h_N,h_N],
    Z_N|_Γ=2i h_N Im(conj(q)Λ_D(qh_N))/conj(q),                (6.1)

where O(ρ)=U_{D_ρ}-U_D as an X-valued outgoing difference.
The normal sign follows also by differentiating the zero trace:
W_N|_Γ=-h_Nq and
Z_N|_Γ=2h_NΛ_D(qh_N)+Hh_N²q-g_Nq. Substituting the COMPLETE
g_N cancels its real part and yields (6.1). Thus the target factor
below is +i/4 for the plus tensor and -i/4 for the minus tensor.

The accepted repaired native91c §6e–§7 estimate, specialized to
our exactly linear actual-q phases, is

    ||NZ_N^{ε_s}-ε_s(i/2)E_D[r/conj(q)]||_X
                                      ≤C_Z λ/N.              (6.2)

To justify the parameter dependence, its weak error is bounded by
C_* A_8²||b_test||_{C8}/N, with A_8=Σ||a_j||_{C8}. Our
normalized amplitudes have one uniform Gevrey-s pair, hence
A_8≤C_8sqrt(λ). The actual test family is ωP_D/conj(q) and
ωK_D/conj(q); its uniform C8 bounds follow from P.3. The fixed
finite phase list has the positive κ_min and κ_mix in P.4.
Native91c's exact estimate treats every mixed cosine phase,
the entire outgoing/incoming smoothing difference, and the
complete fixed-body local-symbol remainder. Its constant depends
on the finite fixed-body seminorm list printed there. This is
a legitimate reuse of its fixed-body estimate; it asserts no
new uniform bound on those seminorms over moving bodies.

The same accepted fixed operator bounds give, for every fixed m,

    ||h_N||_{C^m}≤C_m sqrt(λ)N^m,
    ||g_N||_{C^m}≤C_m λN^{m+3}.                               (6.3)

These finite norms are used ONLY for the physical Taylor remainder;
the entire Gevrey output was proved separately in (5.12). Put
τ=sqrt(λ)t. Native91c §4 gives a fixed C¹ ball with an analytic
actual map O into the full X, fixed first/second derivative bounds
and cubic remainder. Inserting the SINGLE graph th_N+t²g_N/2
gives, for its terms beyond tW_N+t²Z_N/2,

 ||Rem(N,t)||_X≤C[|τ|³N^5+|τ|^4N^8+(|τ|N+|τ|²N^4)^3].        (6.4)

The first two terms are the mixed Hessian term and the pure-g
Hessian term. The last is the actual cubic forward remainder.
Choose c_T≤1 so that |τ|N³≤c_T also keeps the graph within this
fixed C¹ ball, using (6.3). For example if that ball radius is
r_T and the two C¹ constants in (6.3) are at most C_T, take
c_T=min(1,r_T/(4C_T)). Then (6.4) is bounded by

    C_R λ^{3/2}|t|³N^5.                                     (6.5)

Neither an N-dependent Taylor radius nor a missing mixed term is
being suppressed. The full inverse, unchanged original plane load,
metric and mass coefficients, and full complex observations are
those of native91c §4 throughout.

Set t=sqrt(εN). The quadratic coefficient satisfies
t²/(2ε)=N/2. Combining (5.3), (6.2), (6.5) proves exactly (S10),
with C_2=C_Z/2 and C_3=C_R. Its admissibility condition is
sqrt(λε)N^{7/2}≤c_T. No m_N-dependent choice has occurred.

## P.7. Explicit logarithmic schedule, accuracy and full-norm rate

Write v=s_+, a=s/s_+<1 and let 0<α<1/2. Define

    A=max(1,2/c), L=log(1/ε), N=ceil((AL)^s),
    δ=1/2-α,
    B_0=2^{1+1/v}b A^a,
    C_G=max(C_h,C_g)[sqrt(2)A^{s/2}+2A^s],
    D_1=sqrt(2)C_1 A^{s/2},
    D_3=2^{13/2}C_3 A^{13s/2},
    D_T=2^{7/2}A^{7s/2}.                                    (7.1)

For L≥1, (AL)^s≤N≤2(AL)^s. Thus (5.12) yields

    |ρ_ε∘X_0|_{v,ρ_+}
       ≤C_G λ L^s exp(-L/2+B_0 L^a).                         (7.2)

The elementary bound log L≤sqrt(L) for L≥1 follows by maximizing
log L/sqrt L (its maximum is 2/e<1). Therefore if

    L≥L_G:=max((2B_0/δ)^{1/(1-a)},(2s/δ)²,1),                (7.3)

then B_0 L^a≤δL/2 and s log L≤δL/2. Equation (7.2) is at most
C_G λ exp(-αL), proving (S9) at the stated fixed positive width.
For example α=1/4 is allowed. This is an entire Gevrey norm.

For the three error terms in (S10), cA≥2 and L≥s² give

    first term ≤D_1sqrt(λ)exp(-L),
    second term≤C_2λ/(AL)^s.                                 (7.4)

For L≥(26s)², (13s/2)log L≤L/4, so the third term is at most
D_3λ^{3/2}exp(-L/4). The same lower bound on L implies
(7s/2)log L≤L/4; hence the actual Taylor condition follows from
D_Tsqrt(λ)exp(-L/4)≤c_T.

Let T_6 be the finite norm of the complete normal-extension map
from |ρ∘X_0|_{v,ρ_+} to its ambient C6 norm. It can be bounded by
the fixed chart/extension constant times
Σ_{j=0}^6(j+1)(j!)^vρ_+^{-j}. Let δ_geom>0 be the explicit
physical neighborhood chosen in P.8 below. With log_+(x)=max(0,log x)
for x>0 (zero if x=0), take

 L_*=max {
   1, N_0^{1/s}/A, (26s)², L_G,
   log_+(3D_1sqrt(λ)/η),
   A^{-1}(3C_2λ/η)^{1/s},
   4log_+(3D_3λ^{3/2}/η),
   4log_+(D_Tsqrt(λ)/c_T),
   α^{-1}log_+(T_6 C_Gλ/δ_geom)
 }.                                                         (7.5)

All quantities on this right side have been defined independently
of ε. Set ε_*=exp(-L_*). Every 0<ε≤ε_* then has N≥N_0,
satisfies the actual Taylor condition, has all three errors ≤η/3,
and lies in the physical neighborhood. This proves the prescribed
ε assertion, rather than only a favorable sequence. The integer
frequency switches need not give a continuous parameterization
away from zero; no such assertion is used or made.

The order gap is visible in (7.3): the exponent is
1/(1-a)=s_+/(s_+-s). This bound can deteriorate severely as the
orders approach each other. Other constants and widths depend on
s through the cutoffs and on s_+ through the full boundary
recurrence. There is no gap-independent or endpoint bound.

## P.8. Legal geometry, actual zero and exact limits of the result

Use the complete tubular ambient extension from native91c §4
(equivalently native9c II.5), supported away from B and the outer
representation surfaces. It is a bounded linear extension in each
finite C^j norm and identity off the fixed source collar. Choose
an ambient C6 radius δ_geom satisfying all of the following finite
conditions: the displacement derivative has norm <1/2; displacement
is less than half the original positive D-to-B clearance and a
quarter of the fixed tube thickness; and it lies in the native9c
C6 physical-conormal continuity neighborhood. The chart/extension
norms convert these conditions to explicit positive upper bounds
for δ_geom; take their minimum and half of any non-strict bounds.

For clarity the zero-persistence bound can be made explicit too.
Fix a small closed q-coordinate disk |z|≤r_* around x_* disjoint
from closure(A). In these actual coordinates q(x(z))=z. Native9c
Part II gives a finite constant C_shape and radius δ_shape such
that, on the chosen ambient ball,

    ||q_{D_ρ}∘x-q_D∘x||_{C1(|z|≤r_*)}
                            ≤C_shape||V_ρ||_{C6}.             (8.1)

Here V_ρ is the complete ambient displacement. The normal graph
and ambient map are identically zero on this disk, so the pullback
in native9c is exactly the fixed x in (8.1). Existence of a common
C_shape follows from its C¹ Banach map by taking a ball on which
its derivative norm is at most 1+twice the derivative norm at zero.
Its finite weak inverse and collar constants are retained.
Impose additionally

    δ_geom≤min(δ_shape/2,r_*/(4C_shape),1/(4C_shape)).          (8.2)

The actual conormal map is then nonzero on the disk boundary,
has the same degree as z, and its derivative is within 1/4 of
identity throughout the disk. It has a zero in the interior and
that zero is transverse. Its location is not prescribed to be x_*.

By (S9),(7.5), ||V_ρ||_{C6}≤δ_geom. The ambient map and all maps
along its isotopy have invertible derivative and are globally
one-to-one: solving x=y-V_ρ(x) is a contraction. They carry the
ENTIRE D, Γ and own exterior onto their complete images. All three
connectedness hypotheses and the one-sided smooth embedded boundary
are preserved. Identity near B preserves the connected shell and
the observer. The full original unit plane remains the fixed load.
The support of h_N is a fixed compact subset of A, and g_N has the
same support because of its leading h_N factor. Thus the final
graph is a lawful smooth real graph with exactly the stated support.

This proves the whole candidate (S8)–(S10) at the fixed-body
scope. It is not a promotion to the fact graph; TASK prohibits a
submission. In particular it does not adopt R2A16 as accepted.

The estimates address every sufficiently small prescribed amplitude
but do not give an output-sized geometric cost: the dominant
shape scale remains sqrt(εN), and the baseline λ is needed even
for small signed profiles. No assertion about a physical target
lying in (S2), a same-body target response price, or a uniformly
bounded right inverse has been proved. A second step would start
from order s_+, whereas this base is analytic. A ladder of orders
would require quantitative moving-body calculus constants, widths
bounded below at a final order, actual-target approximation costs,
and a summable geometry budget. Equations (5.11),(7.3),(7.5) expose
where these additional costs would enter but do not pay them.
No complete second zero wall or original CB counterexample follows.
# R2A17 result

**AUTHOR_UNVERIFIED complete fixed-body two-order one-step candidate.**
No native submission was made or authorized. This is not an accepted
repair or a solution of the original CB problem.

For one fixed actual finite legal body with an analytic protected
patch and transverse actual q zero, arbitrary 1<s<s_+, and every
real supported Gevrey-s profile of zero actual-area mean, S/P constructs
both signed complete compensated N37 responses at EVERY sufficiently
small prescribed ε. The whole complex collar/FF4 response error is

    C_1 sqrt(λ) ε^{-1/2}N^{1/2}e^{-cN^{1/s}}
            +C_2 λ/N+C_3 λ^{3/2}sqrt(ε)N^{13/2}.

With N=ceil((max(1,2/c)log(1/ε))^s) and t=sqrt(εN), this tends to
zero. At a named fixed positive physical-chart width ρ_+, the ENTIRE
real shape norm is at most C_G λ ε^α for every α<1/2 after the explicit
threshold (P.7.5). The exact limit is sign·(i/4)E_D[r/conj(q)].
All mixed phases, the actual complete DtN, the full compensator,
the nonlinear remainder, legal geometry and actual zero persistence
are included.

The new PDE and real-coordinate input is proved internally at the
fixed analytic base, including the nonhomogeneous global H^{1/2}
trace term. R2A16 candidate 58d4591043c22a62 is not treated as a fact.
Accepted native91c17995419db195 supplies its FULL repaired fixed-body
calculus and finite mixed response; native710 and native9c supply
the exact physical example and finite-order conormal continuity.

This does not cover an independently varying Gevrey base ball,
provide h-uniform constants, control an actual target, produce a
same-order self-map or summable changing-order iteration, close a
whole second zero wall, or construct an original-p equal-FF4 pair.
The order-gap dependence is explicit through s_+/(s_+-s), and the
geometric cost is not proportional to ε.
# R2A17 personal source and dependency ledger

Worker stage11r2a; PHAROS; 2026-10-22 UTC. Another reader's source
or audit credit is not inherited. No new external source search,
download, mathematical computation, helper or native gate occurred.

TASK.md was read first and copied unchanged to ASSIGNMENT.md. The
full fixed PROBLEM.md was read. The current expert_guidance/GUIDANCE.md
top/current execution clauses and its Do not cite / superseded
section were read; the initial attempt at currentGUIDANCE.md failed
because that filename does not exist. The large first guidance read
had output truncation; the current top and separately retrieved
do-not-cite section were visible. No complete rereading of the
historical guidance is claimed.

Own local notes/events and the own R2A16 source ledger and S.md were
read. Own R2A16 P.md was read in all ranges, including its actual
flattened coefficients, Dirichlet recurrence, nonzero starting norm,
full nonhomogeneous DtN, kernels and real inverse. This is technique
recall from unverified candidate 58d4591043c22a62, not a predecessor.
R2A17 independently writes the entire needed fixed-base calculation
in P.1–P.3. No moving-base conclusion from R2A16 is invoked.

Narrow gm_search recalls covered the R2A15 failure, R2A16 status and
any reported independent review. No completed sub62 review was found
in the returned narrow results; this is not a claim that none exists.
fact_search preceded the new proof and found native91c as the relevant
verified response input. Long unrelated returned statements were not
adopted. Initial oversized tool-output truncations were followed by
bounded reads of the carrying material.

Native fact 91c17995419db195 was retrieved WITH proof. Its complete
statement and entire integrated repaired proof §§1–8 were personally
read in bounded ranges: exact circulation and divergence lift, fixed
finite positive phase basis, full forward X map, exact whole
compensator, §6a primary calculus scope, §6b complete outgoing DtN
and smoothing radiative part, §6c exact double commutator and fixed
seminorm list, §6d direct oscillatory remainder, §6e all mixed phases,
§7 whole observer family and §8 all nonlinear terms. The source
appendix and original historical C127 body embedded after the repair
were not newly reread in full. Its historical AUTHOR_UNVERIFIED
heading is retained in the saved source, but the retrieved object is
the native accepted fact 91c17995419db195. Its original wrong-P5
version is not used. The saved sources/N37_ACCEPTED.md contains the
returned statement and proof, including its historical appendix.

Native fact 9c6765dbbdd8695f was retrieved WITH proof and its complete
statement was read. The own exact saved Part II extract was read in
full, including the full inverse, fixed load, finite collar estimate,
Fréchet remainder, correct scalar normal factor, C6→C1 continuity
and complete normal extension. Its genericity theorem and unrelated
Part I source-rank argument are not used. P.3/P.8 use only the
specified complete weak and finite-order continuity scopes.

Native fact 710f3a7e2925744b was returned with its full statement in
the initial fact retrieval; its actual finite construction and
protected spherical patch are also documented in the own R2A16
proof/source ledger read this round. Its entire long transmission
proof was not newly reread. The example is cited only for existence
of one fixed finite legal body and an actual transverse conormal
zero on that analytic patch; no parameter-uniform estimate is used.

Technique attribution: M. K. Venkatesha Murthy, A remark on the
regularity at the boundary for solutions of elliptic equations,
Annali della Scuola Normale Superiore di Pisa, series 3, 15(4)
(1961), 355–370, paper identifier ASNSP_1961_3_15_4_355_0.
https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0/
Its original printed pp.356–370 were personally viewed in R2A16;
they were not newly downloaded or re-viewed this round. The current
proof reconstructs the full scalar recurrence internally and does
not invoke the source theorem as an external black box. No arXiv
identifier or theorem-search metadata is invented. There are no
external_refs submission fields because no submission is authorized.

Historical C127 full compensated response and C095 positive-width
iteration retain their credited scopes. This new fixed-base
prescribed-amplitude/order-loss argument is not a claim of worldwide
historical novelty or an automatic endpoint transplant. No entire
historical library was reread or re-proved.

Skills read and applied: query-memory for recall; obtain-immediate-
conclusions for the scale normalization; direct-proving for the
integrated local-PDE/carrier/response proof screen; construct-
counterexamples for the global-trace, equal-order and width stress
checks recorded in SELF_AUDIT. These are internal proof steps,
not separate trivial fact submissions.
# R2A17 self-audit and exact status

AUTHOR_UNVERIFIED. This is the author's audit of the whole S/P object,
not independent verification, native acceptance, or a substitute for
the sole gate. TASK.md says no fact_submit; none was called.

## The assignment's substantive checks

1. **Independent domains first.** S.md fixes one actual finite legal
   body, analytic reference chart/collar, its actual q-image and
   annuli, a separate width ρ and norm bound M for the actual-area
   mean-zero profile space, and the entire complex observer/FF4
   compacts. The profile ball is not an output image. This is the
   fixed-body option in TASK; it is not a theorem on the independently
   specified moving-base ball of R2A16.

2. **Actual PDE, not a smooth-kernel inference.** P.2 gives a complete
   local zero-Dirichlet factorial recurrence, including the finite
   weak H² entrance, nonzero starting norm, every lower-order
   coefficient and every normal derivative. P.3 pays the full
   original-plane norm with K_*, and separated Green/FF4 loads with
   K_* or C_E. Analyticity is local to the actual analytic patch;
   distant C∞ geometry is retained in the full solver.

3. **Nonhomogeneous DtN.** P.3 subtracts a local constant-normal
   trace lift, pays both of its tangential derivatives, includes its
   full global H^{1/2} trace norm, and writes the complete conormal
   formula before noting the simplification in an orthogonal collar.
   P.5 applies that estimate at s_+ with an explicitly exponentially
   growing input norm. The output width is independent of amplitude,
   so it is independent of N. There is no hidden high-norm cost.

4. **Real coordinates, area and division.** P.3 proves the real q
   inverse by a normalized derivative majorant, retains the actual
   inverse-Jacobian and image margins, computes the induced area
   density and reciprocal via the real calculus, and uses a cutoff
   supported away from zeros for 1/q. Here q analyticity was itself
   proved from the PDE at order 1. No source holomorphic continuation
   is asserted for a Gevrey-s function with s>1.

5. **Arbitrary profiles and full finite mixing.** P.4 gives the
   compact annular divergence lift with actual μR, including the
   periodic antiderivative and its exact zero-mean condition. It
   constructs Gevrey cutoffs and a finite positive tensor basis.
   λ=1+2M/δ_0 pays the profile amplitude; normalized envelopes have
   a common Gevrey-s pair. Successive fixed phase scalings pay all
   sum/difference noncriticality conditions. No carrier count grows
   with N, and no positive root is taken at a vanishing support edge.

6. **Whole quadratic and cubic response.** Native91c's repaired
   §6a–§7 calculation was read and reused at its exact fixed-body
   scope. Its explicit C8 dependence makes (6.2) uniform over the
   normalized Gevrey profile ball. The full g_N is formed before
   applying the exact second-jet identity. Both Hessian cross terms
   and the complete cubic actual-forward remainder appear in (6.4).
   The original wrong-P5 version is not used.

7. **Prescribed ε.** N=ceil((A log(1/ε))^s), t=sqrt(εN), and
   t²/ε=N hold for every positive sufficiently small ε. The first
   variation uses an upper stretched-exponential bound only. There
   is no assumption on m_N's lower decay or monotonicity. Equations
   (7.3) and (7.5) give a finite threshold simultaneously paying
   accuracy, actual Taylor validity, geometry, and the entire norm.
   The integer switches do not give positive-ε continuity; the
   theorem does not claim it.

8. **Full Gevrey norm and explicit rate.** P.5 records each width
   reduction, including composition, nonhomogeneous forcing, local
   PDE, reciprocal/cutoff and products. The fixed ρ_+ in (5.11)
   is strictly positive. The proof gives C_G λ ε^α for any α<1/2,
   not just convergence of every finite C^j seminorm. Finite
   Sobolev/C^j bounds in P.6 are used only for the forward Taylor
   estimate, not to prove the Gevrey bound.

9. **Legality and physical zero.** P.8 pays the complete ambient
   isotopy, unchanged observer and positive gap, and uses native9c
   C6→C1 actual-conormal continuity with a quantitative q-disk
   degree/derivative margin. Geometry is fixed near the original
   zero, but its conormal is not prescribed there; a nearby actual
   transverse zero persists. Both physical signs use the original
   coefficient-one p separately.

## Direct stress checks

The following checks were performed as internal steps, not promoted
into separate facts or a new counterexample project.

* **Global H^{1/2} term cannot be dropped.** On the same actual body,
  choose a nonzero smooth trace b supported on an open patch disjoint
  from the analytic source patch. The full outgoing solution E_Db
  has zero local Dirichlet trace. If its normal derivative vanished
  throughout an open part of that patch, extension by zero through
  the patch would solve the constant-coefficient Helmholtz equation
  distributionally (both value and normal jumps are zero). Local
  unique continuation, and then continuation in the connected own
  fluid, would force E_Db=0 and contradict the nonzero trace b.
  Thus an estimate using only the local norm of b is false. This
  test is compatible with (3.8), which retains the global term and
  its full inverse cost. It refutes the omitted-term shortcut, not
  the present theorem or the physical mechanism.

* **Amplitude must not enter the output growth constant.** In the
  composition bound (1.6), the N-dependent outer amplitude A_N
  multiplies the result; the growth constant depends on its fixed
  derivative scale B and on the fixed inner Q. The local PDE
  recurrence likewise makes H_U linear in E+J_F while B_U is
  independent of them. This prevents an N-dependent width collapse.
  Deriving only a separate finite C^j estimate would not pass this
  check and is not used for the requested norm.

* **Equal-order endpoint is not smuggled in.** If s_+=s, the exponent
  a in (7.2) becomes one; (7.3) is unavailable and the relative
  constants matter. The proof specifically uses a<1. This is a
  failure of this endpoint budget, not a counterexample to any
  same-order physical theorem.

* **Nonzero starting norm and normal derivatives.** Setting F=0 in
  (2.12) leaves N_{-2},N_{-1},N_0 and hence the actual global solution
  norm in M_T. The normal induction (2.18) includes all β, not only
  tangential ones. These checks exclude the two most damaging
  shortcuts in a boundary factorial argument.

* **Factor/sign and normalization.** The compensated trace is
  2i h Im(conj(q)Λ(qh))/conj(q). Native91c gives its N-scaled limit
  as ±(i/2)E_D[r/conj(q)]. Multiplication by t²/(2ε)=N/2 gives
  exactly ±i/4. The full FF4 kernel uses its built-in 1/(4πR)
  convention, so no extra 4π is inserted.

* **Support and periodicity.** The radial integral in (4.3) vanishes
  above b_1 precisely because it is A_r-A_r. Periodicity of B_r
  uses ∫μr=0; omitting μ would generally invalidate it. The total
  g_N has h_N as a factor, so remote DtN response does not enlarge
  its support. The q chart is injective on V_mid, preventing extra
  physical preimages after composition.

The direct proof screen is complete at author level; no counterexample
to its stated fixed-body hypotheses was found. That is not a correctness
verdict. The full local recurrence and all-order compensator estimate
remain substantive new author claims requiring whole-object review.

## Scope limits and next useful work

The constants can be poor. The full resonant inverse enters amplitudes
and q-inverse widths; finite phase rescalings, small annulus clearances,
observer clearance and the order gap enter the threshold. In particular
the exponent s_+/(s_+-s) is visible in L_G. No h-uniformity is claimed.

The output need not be analytic and is only controlled at order s_+.
The proof does not claim a uniform moving-base pseudodifferential
remainder, a same-order self-map, a common final iteration width,
an actual target in the response class, an inverse price proportional
to ε, or summable corrections. Historical C127/C095 mechanisms are
credited at their scopes; this does not transplant their endpoints.

Recommended next step is one whole-object read at the fixed-body
two-order scope, particularly P.2–P.5. Any later iteration/target
consumer needs new quantitative input and must respect N41's actual
cost obstruction and the same-body support geometry. No automatic
successor or gate is authorized in this round.
