# Prescribed finite C127 response with a finite-order geometric budget

Worker stage11r2a, R2A13. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED. No native verification is authorized or made.
The original reviewed C127 theorem retains its original credit. The new
assertion is the prescribed-response scaling and its geometric and uniformity
consequences below, not a new review of the historical theorem.

## Fixed physical data

Fix k>0 and d in S² before the geometry, and retain the sole incident field
p(x)=exp(ik d·x), with coefficient exactly one. Let D and B be nonempty
bounded open subsets of R³ with path-connected material, compact connected
smooth embedded one-sided complete boundary, and connected complete own
exterior. Assume closure(D) is compactly contained in B and the shell
B\closure(D) is connected. Put Γ=∂D and γ=dist(closure(D),∂B)>0.
All boundaries are C∞, with no restriction on handles or interior resonances.

Let U_D=p+s_D be the actual sound-soft total field on
G_D=R³\closure(D), with U_D=0 on Γ and outgoing s_D. Let ν point from
material into its own fluid, q=∂νU_D, H=div_Γν, E_D the complete outgoing
Dirichlet solution operator, and Λ_D=∂νE_D the complete exterior DtN.
Every far field uses FF4: v(rθ)=exp(ikr)v^∞(θ)/(4πr)+O(r^-2).

Fix one C127 profile: a real a∈C∞_c(U), and a real smooth phase φ on a
neighborhood of supp(a), where U is a fixed wall coordinate patch on which
q does not vanish. There is a fixed compact neighborhood K₀ of supp(a)
inside U on which |q|≥c_q>0 and |∇_Γφ|≥c_φ>0. Define

    J=Im(conjugate(q)∇_Γq),   e=∇_Γφ/|∇_Γφ|,
    r=div_Γ[a²|∇_Γφ|^-1(I-e⊗e)J],
    V=(i/4)E_D[r/conjugate(q)].

Assume that this GIVEN generated r is nonzero. The supported divisions and
products extend by zero away from U. The result does not select a profile
for an arbitrary r and does not provide both signs of a direction.

Use the strong fixed-observation norm of original C127. More explicitly,
fix σ>0, a compact real collar K of the ENTIRE ∂B in G_D, a smooth
outward offset Γ′ of Γ lying strictly inside B and outside the deformation
support, and η>0 with dist(K,Γ′)>2η. Put

    K_σ={ζ∈C³: ζ·ζ=1, |Im ζ|≤σ},
    K_η^C={x+iy: x∈K, |y|≤η},
    ||v||_X=sup_(K_σ)|v^∞|+sup_(K_η^C)|v|.

The complex dot is bilinear. The last term is the holomorphic extension
of the actual outgoing representation on Γ′. It is not a physical field
inside material. All real points of K remain in the true common fluid.
The collar and complex width can be shrunk once at the outset, and are
then fixed. This X controls the entire ∂B value and same-oriented normal
trace in every fixed C^j norm by fixed Cauchy estimates.

For a positive integer N set, on the whole Γ,

    h_N=a cos(Nφ),
    g_N=Hh_N²+2h_N Re(Λ_D(qh_N)/q),
    ρ(t,N)=t h_N+(t²/2)g_N.

Both profiles are real and supported; g_N retains the FULL outgoing DtN.

## Prescribed-scale statement

For every nonnegative integer m put

    M=max{m,6},   Q=2M+3,   δ_m=1/Q,
    β_m=(M-m+1)/Q.

There are fixed finite constants C,A_0,…,A_M and ε₀>0 such that for
EVERY real 0<ε<ε₀ the explicit choices

    N(ε)=ceil(ε^(-1/Q)),   t(ε)=sqrt(εN(ε)),
    ρ_ε=ρ(t(ε),N(ε))

give a finite smooth real normal graph with lawful complete material
D_ε, satisfying

    ||(U_Dε-U_D)-εV||_X ≤ C ε^(1+1/Q),                 (1)
    ||ρ_ε||_(C^j(Γ)) ≤ A_j ε^((M-j+1)/Q),  0≤j≤M.   (2)

In particular (2) gives the requested C^m bound with exponent β_m>0.
The difference in (1), not the total field separately, is outgoing.
Neither ε nor t changes the incident coefficient.

The complete material, boundary, and own exterior of D_ε are the images
of those of D under a smooth compactly supported ambient isotopy which
fixes a neighborhood of ∂B. The connected shell is carried to the new
connected shell. The gap is at least γ/2. Fix at the outset a sufficiently
small r₀>0 with 4r₀ below a tubular radius of Γ and with the deformation
collar contained inside Γ′ and B. The smallness thresholds in the proof
ensure reach(∂D_ε)≥r₀ for all ε<ε₀. Every original CB condition is
retained, and simple connectivity is preserved if present at the base.

The field V is nonzero. After decreasing ε₀,

    (||V||_X/2)ε ≤ ||U_Dε-U_D||_X ≤ (3||V||_X/2)ε.

Thus these are distinct finite physical shapes with responses comparable
to the prescribed scale, not a formal rescaling of an old sequence.
For the fixed nonzero profile there is also c>0 such that

    c ε^((M+1)/Q) ≤ ||ρ_ε||_C⁰ ≤ A_0 ε^((M+1)/Q).     (3)

Consequently this is a Hölder cost, not a linear-cost correction.
The constants depend on the fixed D,k,d, observation/gap/collar data,
profile seminorms, and the chosen finite m. No numerical values or
uniformity in a degenerating base geometry or gap are asserted.

## Low orders and a known transverse conormal zero

For m=0 and m=1 the SAME conservative choice M=6 gives

    δ=1/15,  β_0=7/15,  β_1=2/5,
    ||ρ_ε||_C²=O(ε^(1/3)),  ||ρ_ε||_C⁶=O(ε^(1/15)).

Thus the low-order claims actually pay stronger geometry. Small C⁰
norm alone is not asserted to preserve embeddings, and small C¹ norm
alone is not asserted to give a uniform reach or conormal C¹ continuity.

Suppose in addition that a specified y₀∈Γ has q(y₀)=0 and the real
linear derivative D_Γq(y₀):T_y₀Γ→R² is invertible. Native fact_id
9c6765dbbdd8695f supplies the actual scalar conormal pullback map,
continuously Fréchet differentiable from a fixed small C⁶ ambient
displacement ball to C¹(Γ). Its use, including the physical normal
factor, is detailed in P.md. For the maps Ψ_ε realizing our normal graphs,

    ||q_Dε∘Ψ_ε-q||_C¹ ≤ C_q ε^((M-5)/Q).             (4)

In a fixed sufficiently small chart about y₀ there is a unique nearby
zero y_ε of that scalar pullback; it is transverse and its coordinate
distance from y₀ is O(ε^((M-5)/Q)). The corresponding physical zero is
Ψ_ε(y_ε). A fixed finite collection of known transverse zeros persists
by taking the minimum threshold. No assertion about all other q zeros
is made. In particular fact_id 710f3a7e2925744b may supply its specified
two actual finite-positive-channel zeros, after that physical D is fixed;
it does not assert that every zero of that D is transverse.
The sufficient order six is the accepted continuity scope, not a claim
that six is optimal.

## Uniformity for supplied compact profile families at the same base

Here is the precise additional family scope proved in P.md. Keep D,B,k,d,
X, all geometric collars and a fixed compact support K₀⊂U unchanged.
Let λ run over a compact subset P of a finite-dimensional Euclidean
space. Supply real smooth profiles a_λ,φ_λ, with supp(a_λ)⊂K₀, phases
defined on one fixed neighborhood U₀ of K₀, and

    inf_(U₀)|q|≥c_q>0,
    inf_(λ∈P,y∈U₀)|∇_Γφ_λ(y)|≥c_φ>0.

For the chosen M require uniform finite spatial seminorm bounds through
some order R≥max{M+4,R_osc}. Here R_osc is a fixed finite order sufficient
for the original C127 order-minus-one oscillatory remainder O_L²(N^-2)
and its nonstationary cross terms on the fixed atlas. Original C127
specifies finite-seminorm dependence but does not print a numerical
R_osc; no minimal derivative count or explicit dependence on R_osc is
claimed here. A jointly smooth family on a neighborhood of P×closure(U₀)
has all the finite bounds needed. No parameter derivatives are needed
for the uniform norm estimates themselves.

Then (1)–(2), the same N(ε), t(ε), the same ε₀, and the stated gap,
reach, and optional (4) hold uniformly in λ, with r_λ,V_λ substituted.
This follows by tracking the finite seminorms in the original proof,
including the full observation kernels, not by taking a supremum of
uncontrolled pointwise constants. If λ↦(a_λ,φ_λ) is continuous in the
required finite seminorms, then λ↦ρ_(ε,λ) and its actual observations
are continuous for each fixed ε. For a smooth family they are smooth
at fixed ε. If r_λ≠0 for every λ and this parameter continuity holds,
compactness gives min_λ||V_λ||_X>0 and the response comparability is
uniform. Without that condition the upper error statement still holds,
but no uniform nonzero response size is asserted.

This is uniformity for SUPPLIED profiles on one fixed physical base.
It does not choose profiles from arbitrary target data, control a growing
number of profiles, invert a response map, move the base D or observation
B, or remain uniform as q/phase nondegeneracy or geometric gaps vanish.

## Selection and endpoint limitations

The integer choice N(ε) is generally discontinuous at its frequency
switches. The corresponding shape is piecewise smooth in ε and extends
continuously to ρ_0=0 in C^M, but continuity at positive switch values
has not been obtained and cannot be inferred from (1)–(2). No degree
argument depending on a continuous ε-selection is furnished.
At a fixed ε the common integer is independent of λ, so the family
continuity just stated is a different, valid assertion.

For fixed M this power-law family does not in general converge in C∞.
It does converge in the stated finite norms; every individual shape is
C∞. The historical source-norm sequence had a different, stronger
all-finite-orders convergence property, which is not transferred here.

There is no whole zero wall, signed or arbitrary-r realization, target
inverse, cumulative iteration, infinite-step legal limit, or equal-FF4
pair in this result. A summable sequence of the displayed upper costs
at uniformly controlled fixed data is an arithmetic consequence only;
the needed uniform moving-base hypotheses and target choice are not
provided. The original complete CB problem remains open.
# Proof of the prescribed-scale author proposition

Execution backend: PHAROS. AUTHOR_UNVERIFIED, no gate.
All notation and physical hypotheses are those of S.md. The original
C127 candidate002 is the reviewed historical analytic input at its exact
scope. This manuscript proves the new parameter choice and its consumers;
it does not promote the historical source or this manuscript into a new
native fact. The sole native input used for the optional conormal-zero
consumer is fact_id 9c6765dbbdd8695f at its actual C⁶→C¹ shape scope.
Fact_id 710f3a7e2925744b is only an available example of known transverse
zeros once its positive-channel obstacle has been fixed.

## 1. Precisely retained original input

The exact C127 candidate002 PROOF.md has 167 logical lines and SHA256
d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074.
Its STATEMENT.md has SHA256
a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7.
Source paths, original reviews, exact ranges read and hashes are in
SOURCE_READINGS.md. Its P §§1–2 fix the actual outgoing forward inverse,
unchanged plane load, common normal chart and strong norm X. In particular
there is a radius a_T>0 and constants B₁,B₂,B₃, independent of a,φ,N,t,
for the analytic full observation map F on that C¹ graph ball:

    ||DF(0)f||_X≤B₁||f||_C¹,
    ||D²F(0)[f,g]||_X≤B₂||f||_C¹||g||_C¹,
    ||F(ρ)-F(0)-DF(0)ρ-D²F(0)[ρ,ρ]/2||_X
                       ≤B₃(||ρ||_C¹)^3.              (5)

The fixed inverse acts on the whole exterior truncated by a fixed sphere
with its FULL outgoing DtN; the load is (∂r-Λ_R)p and is unchanged by
the collar map. Metric and mass coefficients are retained. Interior
Dirichlet resonances are not excluded. In X, outgoing representations
on Γ′ provide direct holomorphic observation bounds. A small far field
is not used as an inverse estimate for near-field values.

Let W_N and Z_N be the first and second Eulerian derivatives along the
single real path t↦t h_N+t²g_N/2. Original P §3 gives exactly

    W_N=-E_D[qh_N],
    Z_N|_Γ=2h_NΛ_D(qh_N)+Hh_N²q-g_Nq
          =2i h_N Im(conjugate(q)Λ_D(qh_N))/conjugate(q).       (6)

The identity ∂ν²U_D=-Hq comes from the complete zero Dirichlet trace.
The acceleration g_N is real. It cancels the q-parallel part while
retaining the actual radiative imaginary part. Normal rotation, pullback
metric/mass and every actual source change belong to (5)–(6).

Original P §§4–5 prove, in this same fixed X,

    m_N:=||W_N||_X≤C_L N^-L for every fixed integer L≥0,
    ||NZ_N-(i/2)E_D[r/conjugate(q)]||_X≤C_s/N.        (7)

These are uniform complete-kernel estimates, not pointwise angular
ones. The imaginary outgoing DtN is smoothing, not set to zero. The
commutator transposition factor 1/2 and the two real-cosine signs supply
the weak coefficient 1/4; (6) supplies 2i. The independent Taylor factor
1/2 will be used below. The single-profile cross terms have phase 2Nφ.
No assertion about several distinct phases is imported.

Original P §7 proves, for each fixed j,

    ||h_N||_C^j≤H_jN^j,  ||g_N||_C^j≤G_jN^(j+3),     (8)
    ||Rem(N,t)||_X
      ≤C[|t|³N⁵+|t|⁴N⁸+(|t|N+|t|²N⁴)³]
      ≤C_R|t|³N⁵,                                  (9)

provided |t|N³≤1 and ||ρ(t,N)||_C¹<a_T. Here

    F(ρ(t,N))-F(0)=tW_N+(t²/2)Z_N+Rem(N,t).          (10)

For clarity, the mixed Hessian contributions in (10) are t³D²F[h_N,g_N]/2
and t⁴D²F[g_N,g_N]/8; their bounds are the first two terms of (9).
The third term is the full cubic Taylor remainder from (5). Thus using
(9) does not discard a source derivative or absorb an N-dependent
constant into an unquantified o(t²).

Strict positivity of m_N is true in C127 but is not needed below.
No lower bound, monotonicity or numerical evaluation of m_N is used.

## 2. Error exponents before fixing the recipe

Take N=ceil(ε^-α), 0<ε≤1, with α>0, and t=sqrt(εN). Then
ε^-α≤N≤2ε^-α and t²/N=ε exactly. Since V=(i/4)E_D[r/conjugate(q)],
(7), (9), and (10) give

    ||F(ρ)-F(0)-εV||_X
      ≤C_L ε^(1/2)N^(1/2-L)+C ε/N
                                  +C_R ε^(3/2)N^(13/2).     (11)

For L>1/2 the three powers of ε are respectively

    1/2+α(L-1/2),   1+α,   3/2-13α/2.               (12)

Meanwhile (8) gives

    ||ρ||_C^j≤H_j ε^(1/2)N^(j+1/2)
                           +(G_j/2)εN^(j+4).        (13)

Its powers are 1/2-α(j+1/2) and 1-α(j+4); the latter exceeds the
former by 1/2-7α/2. The remainder condition itself is

    tN³=ε^(1/2)N^(7/2)≤2^(7/2)ε^(1/2-7α/2).        (14)

Therefore the directly available tradeoff, for control through order M,
is 0<α<min{1/13,1/(2M+1)}. Take a finite L large enough that
α(L-1/2)-1/2>0. One may then take any positive error exponent no larger
than

    min{α, 1/2-13α/2, α(L-1/2)-1/2},                (15)

and the C^j upper exponent 1/2-α(j+1/2). These statements use the same
ε,N,t throughout. They are sufficient exponents from the supplied
coarse bounds, not impossibility claims for better estimates or designs.

## 3. One explicit recipe for every finite m

Put M=max{m,6}, Q=2M+3, α=1/Q, and use ONLY the finite linear decay
order L=M+3. The linear exponent in (12) is

    1/2+(M+5/2)/Q=1+1/Q.

The symbol error has that same exponent. The nonlinear exponent is

    3/2-13/(2Q)=1+(M-5)/Q≥1+1/Q,

since M≥6. Equations (11)–(12) thus prove (1) whenever the graph is
admissible. All constants are fixed before ε is chosen.

In (13) the first exponent is (M-j+1)/Q and the second is
(2M-j-1)/Q. Their difference is (M-2)/Q>0. For 0<ε≤1, take

    A_j=H_j 2^(j+1/2)+(G_j/2)2^(j+4).

Then (13) proves (2). In particular every norm through C^M tends to
zero, including C¹, C² and C⁶. Also (14) becomes

    tN³≤2^(7/2)ε^((M-2)/Q)→0.                       (16)

This pays the remainder condition independently of m_N. If (7)–(8)
start only at a fixed frequency N₀, impose ε≤N₀^-Q.

Here is an explicit threshold prescription in terms of fixed constants.
Let b₁>0 be smaller than a_T and the C¹ ambient-diffeomorphism radius;
let b₂>0 be the C² reach radius constructed in §4. Choose ε₀ less than

    1, N₀^-Q, 2^(-7Q/[2(M-2)]),
    (b₁/A_1)^(Q/M),
    (b₂/A_2)^(Q/(M-1)),
    (γ/(2A_0))^(Q/(M+1)).                            (17)

The thresholds can be decreased to make every required inequality
strict. Additional fixed margins in §§4–6 are imposed in the same way.
This is a quantitative exponent/threshold prescription once the fixed
source constants are supplied; the historical proof gives no numerical
values for those constants, and none are invented here.

For m=0 or 1, M=6 and Q=15; the exponents printed in S.md follow
by substitution. More generally the weakest controlled geometry norm,
C^M, has exponent 1/Q. This balances that norm with the error gain.

## 4. Complete material legality, gap and a fixed reach

Take r₀>0 sufficiently small that the base normal coordinate map
T₀(y,s)=y+sν(y) is a smooth embedding on |s|<4r₀ and its closed
2r₀ tube is strictly inside Γ′ and B. It may also be taken with
4r₀<γ/2. Choose a fixed smooth cutoff χ(s), equal to one near zero
and zero before |s| reaches 2r₀. Set

    Ψ_ρ(T₀(y,s))=T₀(y,s)+χ(s)ρ(y)ν(y),

and use the identity off that tube. Its displacement has norm
||Ψ_ρ-I||_C^j≤E_j||ρ||_C^j for each fixed j. In particular, if
E_1||ρ||_C¹<1/2, its derivative differs from I by less than 1/2.
For every target z the equation x=z-(Ψ_ρ(x)-x) is a contraction on
R³, since the displacement is globally Lipschitz with that bound.
This proves a global smooth orientation-preserving inverse. The maps
Ψ_(sρ), 0≤s≤1, give an isotopy.

Define D_ρ=Ψ_ρ(D). Its entire boundary and entire own exterior are the
images of Γ and G_D. Nonemptiness, boundedness, the material side,
smooth embeddedness and all three connectedness conditions follow
from this global homeomorphism and local diffeomorphism. It is identity
outside a compact subset of B, so Ψ_ρ(B)=B and
Ψ_ρ(B\closure(D))=B\closure(D_ρ). Thus the whole shell is connected.
Its support is inside Γ′, so every real observation point of K remains
in the actual fluid and the fixed outgoing representation stays valid.

Since every point moves by at most ||ρ||_C⁰, (17) ensures
dist(closure(D_ρ),∂B)≥γ-||ρ||_C⁰≥γ/2.

We also verify a positive REACH, rather than infer it from C¹
smallness. Write S=dν on the tangent bundle. The graph tangent map is
(I+ρS)X+(dρ·X)ν. If ||ρ||_C⁰||S||_∞<1/2, its outward unit normal,
pulled back to Γ, is

    n_ρ=[ν-(I+ρS)^(-T)∇_Γρ]
                 /sqrt(1+|(I+ρS)^(-T)∇_Γρ|²).

Consequently ||n_ρ-ν||_C¹≤C||ρ||_C² on a fixed small C² ball.
Choose a second cutoff χ₁, equal to one on |s|≤r₀ and supported
in |s|<2r₀, and extend to all R³ the displacement

    Z_ρ(T₀(y,s))=χ₁(s)[ρ(y)ν(y)+s(n_ρ(y)-ν(y))].

Its C¹ norm is at most C_T||ρ||_C². Choose b₂ so the previous normal
formula applies and C_T b₂<1/2. Then I+Z_ρ is a global diffeomorphism
by the same contraction proof. On |s|≤r₀ it maps T₀(y,s) to

    y+ρ(y)ν(y)+s n_ρ(y).

Hence the actual normal tube of ∂D_ρ is embedded for |s|≤r₀.
Every point at distance less than r₀ from this compact smooth surface
has a nearest point, and its difference vector is normal with length
less than r₀. Two nearest points would contradict injectivity of this
normal tube. This proves reach(∂D_ρ)≥r₀. It uses only the fixed C²
threshold and requires no uniform higher derivative bounds.

## 5. Response size, cost lower bound and finite-order scope

The datum r/conjugate(q) is a nonzero smooth supported function.
The complete outgoing Dirichlet map has nonzero far field on such a
datum: a zero far field would imply a zero solution by Rellich and
continuation in the connected own exterior, contradicting its trace.
This is the same injectivity input already used in C127. Thus ||V||_X>0.
Taking Cε^(1/Q)≤||V||_X/2 in (1) gives response comparability by the
triangle inequality and makes D_ε distinct from D.

Since a is nonzero, choose a small coordinate rectangle where |a|≥a_*>0
and φ is one coordinate. That coordinate ranges over an interval of
positive fixed length. For large N the interval contains a point with
cos(Nφ)=1, whence ||h_N||_C⁰≥a_*. From (8) and (16),

    ||ρ||_C⁰≥t a_*-(t²/2)G_0N³≥(a_*/2)t

for sufficiently small ε. Since
ε^((M+1)/Q)≤t≤sqrt(2)ε^((M+1)/Q), this proves (3).
In particular ||ρ||_C⁰/ε≥cε^(-(M+2)/Q)→∞. The divergence of this
ratio is compatible with every positive Hölder exponent just proved.

One can also see directly why fixed M does not give C∞ convergence.
On a smaller rectangle use a smooth tangent vector field X₀ with
X₀φ=1. For any fixed j,

    X₀^j h_N=aN^j cos(Nφ+jπ/2)+O(N^(j-1))

uniformly there. At suitable points the leading cosine has modulus
one. The C^j norm bounds X₀^j with a fixed constant, so
||h_N||_C^j≥c_jN^j for large N. The acceleration cost divided by
tN^j is at most C_j tN³→0. Thus

    ||ρ||_C^j≥c'_j tN^j.

For j=M+1 the last quantity is bounded below by a positive constant;
for j>M+1 it diverges as ε→0. These statements concern fixed j and
fixed nonzero profile. Every finite graph is nevertheless smooth.
One can choose a larger M in advance when a larger finite norm is needed.

## 6. Persistence of a specified actual transverse zero

Use ONLY the actual continuity assertion of accepted fact_id
9c6765dbbdd8695f: for a fixed D and compact ambient support, the map
V_a↦q_(I+V_a)(D)∘(I+V_a) has a C¹ extension from a sufficiently small
C⁶ displacement ball into C¹(Γ). Its proof II.1–II.5 obtains an H⁴
collar difference bound and the exact physical normal factor

    q_(I+V_a)(D)∘(I+V_a)
      =|(I+DV_a)^(-T)ν| ∂ν[U_(I+V_a)(D)∘(I+V_a)].

No material-zero H¹ limit is being substituted for a conormal trace.
Continuous differentiability implies that the derivative is bounded
on some smaller ball about zero: continuity at zero alone gives this
bound. Integrating along the line segment from zero to V_a yields
a local Lipschitz estimate in these norms. The fixed extension in §4
is bounded C⁶→C⁶. Together with (2) at j=6, this proves (4).

Let κ map a closed Euclidean disk about 0 in R² to Γ with κ(0)=y₀.
Write Q₀=q∘κ, A=DQ₀(0), and Q_ε=q_Dε∘Ψ_ε∘κ. By transversality
A is invertible. Choose a disk of radius b>0 so small that
sup_|x|≤b ||I-A^-1DQ₀(x)||≤1/4. By (4), for small ε,

    sup_|x|≤b ||A^-1(DQ_ε-DQ₀)||≤1/4,
    |A^-1Q_ε(0)|≤b/4.

Then T_ε(x)=x-A^-1Q_ε(x) has Lipschitz constant at most 1/2 and maps
the closed disk into the disk of radius 3b/4. The contraction theorem
gives a unique fixed point x_ε there. It is a zero of Q_ε, and any
zero in the original disk is such a fixed point. The derivative of
Q_ε is invertible throughout that disk because A^-1DQ_ε stays within
1/2 of I. Moreover

    |x_ε|≤2|A^-1Q_ε(0)|=O(ε^((M-5)/Q)).

This proves the precise local persistence and displacement estimate.
For finitely many prescribed zeros take disjoint small disks and a
common minimum threshold. No conclusion is drawn for unspecified or
degenerate zeros. The support of a is away from every q zero; even where
the wall itself is unchanged, the conormal is the actual globally changed
scattering response, which is why the accepted shape-continuity input
is needed. Fact_id 710f3a7e2925744b gives its two stated transverse
zeros only after its ε and then finite positive h have been fixed;
none of the constants here is uniform as that base h tends to zero.

## 7. Proof of the stated profile-family uniformity

We keep the physical D,B,k,d, X, fixed inverse, Γ′, charts, collars,
support K₀ and nondegenerate neighborhood U₀ unchanged. All the
parameter dependence in this section is in a_λ,φ_λ. Uniform upper
seminorm bounds and the lower bound c_φ are essential. Compactness
alone applied to a list of unnamed pointwise constants would not prove
the assertion; the following is the actual dependence check.

(a) The constants in (5), a_T, and the geometric thresholds of §4
do not depend on a or φ. They are fixed at the physical base before
profiles are selected. The complete observation kernels in original
P §5 have uniform source-variable derivatives on the fixed compact
complex output sets; these kernels are likewise independent of λ.

(b) Repeated differentiation of a_λcos(Nφ_λ) gives (8)'s first bound
uniformly for j≤M. To bound its DtN, original P §7 uses the fixed map
Λ_D:H^(j+3)→H^(j+2) and H^(j+2)(Γ)→C^j(Γ). In a Leibniz term
with l derivatives on h_N and j-l on Λ_D(qh_N), the bound is
C N^l N^(j-l+3)=C N^(j+3), not N^(2j+3). Multiplication by the
fixed H and the supported fixed 1/q changes the constants only.
Uniform derivatives of profiles through M+3 suffice for these steps.
There are finitely many products and fixed embeddings. This proves
uniform H_j,G_j and therefore a uniform C_R in (9).

(c) Let P(z,y) denote either complete observation kernel used in (7).
The corresponding linear integral has integrand P(z,y)q(y)a_λ(y)
exp(±iNφ_λ(y)). On a neighborhood of K₀ put
X_λ=∇φ_λ/|∇φ_λ|², with a fixed cutoff outside that neighborhood.
Then X_λ exp(±iNφ_λ)=±iN exp(±iNφ_λ) wherever the integrand is
supported. Integration by parts L times replaces its amplitude by
(X_λ^*)^L(Pqa_λ), divided by (±iN)^L. Here
X_λ^*f=-div_Γ(fX_λ), and no boundary term appears because the
amplitude has compact support. Its L¹ norm is uniformly bounded by
finitely many derivatives of P,q,a_λ and φ_λ through order L+1,
and by powers of c_φ^-1. Derivatives of the smooth rational expression
X_λ are uniformly bounded under the stated hypotheses. Take exactly
L=M+3; the available order M+4 pays this argument. This proves a
uniform C_L for the FIRST, full-X term in (11), not only for its far field.

(d) Here the weak second-jet calculation also has a uniform constant.
In original P §4, write Λ_D=L_D+iK_D, with fixed real symmetric L_D
of order one and fixed smoothing K_D. Let q=u+iv. Then

    C=M_uL_DM_v-M_vL_DM_u,
    R=M_uK_DM_u+M_vK_DM_v.

Both operators are fixed, and for each observation test
b_z(y)=χ₀(y)P(z,y)/conjugate(q(y)), with χ₀=1 on K₀ and supported
in U, the identity

    ∫b_z h C h=(1/2)∫h[M_bz,C]h

is exact. The tests b_z are uniformly bounded in every required finite
seminorm, since c_q>0 and the complete kernels are fixed. The commutator
is a bounded family of order-minus-one operators, with the original
principal symbol

    -|ξ|^-1∇b_z·(I-hat(ξ)⊗hat(ξ))J.

Apply the PRECISE original oscillatory rule: for such an operator P_b,
supported a and noncritical φ,

    P_b(a exp(±iNφ))
      =N^-1 exp(±iNφ)p_-1(y,±dφ)a+O_L²(N^-2),

where the remainder depends on finitely many symbol/amplitude/phase
seminorms. Let R_osc be a finite order sufficient for this stated rule
and its cross-term estimate on the fixed atlas. Upper bounds through
that order, the uniform lower c_φ, and the fixed symbol bounds make
the remainder constant uniform. This is precisely where the finite
order R_osc in S.md is used; the source does not give a numerical value,
so none is asserted. The cross terms exp(±2iNφ_λ) are integrated by
parts with X_λ as in (c); their coefficients contain only the same
finite smooth data and inverse powers of |dφ_λ|. The smoothing R
kernel is handled by repeated integration by parts as well. Choose
enough fixed repetitions to leave O(N^-2) before multiplication by N.
These are finite operations with uniformly bounded data. They yield

    N∫b_z h_N Im(conjugate(q)Λ_D(qh_N))
          =(1/4)∫b_z r_λ+O(N^-1)

uniformly in λ and the whole output z. Equation (6) therefore gives
the second estimate in (7) with one uniform C_s. The radiative smoothing
part is retained throughout, and no new physical incident field is used.

(e) Parts (a)–(d) make every constant entering (11)–(17) uniform.
The same N(ε), t(ε), ε₀, gap and reach hence work for all λ.
The conormal estimate uses a fixed map at D and uniform C⁶ cost,
so it is uniform too if that optional assertion is invoked.

For parameter continuity, fix ε and therefore fix one FINITE N.
Differentiation and composition show continuity of h_N in its needed
finite norms; the fixed DtN and multiplication by 1/q then show
continuity of g_N in C^M. Thus ρ_(ε,λ) is continuous in C^M, hence
in C¹, and the actual forward map (5) gives continuity in X. A supplied
smooth family has the corresponding smooth dependence at fixed N.
The generated r_λ is continuous in C⁰ under the stated bounds and
profile continuity. The fixed separated observation map E_D into X
is continuous on these supported smooth data in a finite norm (indeed
its complete kernels give this directly). Therefore V_λ is continuous.
If none is zero, its norm has a positive minimum on compact P. Applying
the last threshold in §5 with that minimum proves the uniform lower
response estimate. No lower bound for the linear norms m_(N,λ) is needed.

This completes the uniformity proof for the stated fixed-base supplied
families. There is no claim about an arbitrary bounded target set, a
selection of profiles from r, or a varying physical forward inverse.

## 8. Integer selection, summability and the endpoint boundary

On any interval where N(ε) is constant the formulas are smooth in ε.
At ε=n^-Q the selected integer changes between n and n+1, and the
actual profiles a cos(nφ) and a cos((n+1)φ) need not agree. The error
bounds compare both outputs to εV but do not make their shapes equal.
Thus continuity across those positive switch values is not supplied.
Equation (2) does give continuity at ε=0 after setting ρ_0=0 in C^M.
At fixed ε, N is common to all λ; there is no conflict with the valid
parameter continuity proved in §7. We do not interpolate frequencies
or combine two phases to fill a switch, since neither operation is
part of this single-profile integer construction.

If one writes a numerical sequence ε_l and has one uniform cost
constant, then Σ ε_l^β<∞ implies summability of the upper C^m costs.
For example geometric decay has this property for every fixed β>0.
That arithmetic observation supplies neither a target direction at the
next actual shape, uniform fixed-inverse/phase/gap constants as the base
changes, an all-orders smooth limit, nor vanishing residual. No iterative
or whole-wall conclusion is taken from it. In particular the mismatch
at a moving B still contains the original first-order term
h_B(q_B+Λ_B f), with f=U_D|∂B, which this fixed-B proof does not pay.
The prescribed finite response solves only the assignment's cost/scale
arrow for the given C127 direction. The original CB endpoint is open.
