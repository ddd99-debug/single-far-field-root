# A finite low-order budget for the actual positive-scale endpoint

execution_backend: PHAROS. Worker stage11r2a, round 33.
One whole conditional theorem prepared from the complete final corrected
R31 object, source GM 8fadd07da15c0ce2. Its frozen author packet is
preserved. The native verifier determines the status of this consumer.
Every hypothesis and conclusion of the final R31 theorem is retained.
This theorem converts a supplied trajectory into an endpoint; it does
not construct that trajectory or assert infinite H. The ordered direct
predecessors are ac6edaca56e3ddfa, 9c6765dbbdd8695f, affc6ad13adab66d,
be009316fe50f7a8, c9b870abbc056ca4 and 710f3a7e2925744b.

## Actual reference and fixed physical spaces

Fix k>0 and d in S² and keep p(x)=exp(ik d·x), with coefficient one.
A legal CB material is a nonempty bounded path-connected open subset of
R³ with connected compact embedded one-sided C∞ complete boundary and
connected own exterior. Its actual total field U_E=p+s_E solves
(Δ+k²)U_E=0 on the entire own exterior, is zero on the entire wall,
and s_E is outgoing. Material normals point into the own exterior.
FF4 means s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2).

Fix ONE of the actual finite n and positive h*=h instances furnished by
accepted fact_id ac6edaca56e3ddfa. Its reference materials are D* and
B0, where B0 is the solid torus of major radius 32/k and minor radius
8/k, in the frame e3=d. Its complete physical inner source, mouths,
rounding, hidden fluid and finite markings are retained. No numerical
value of n or h is supplied by that existence theorem or invented here.
Every constant below is evaluated on this same fixed instance.

Write E*=D* or B0, Γ_E=∂E*, L=1/k, R=45/k, and

 Ω_E=B_R\closure(E*),
 V_E={u∈H¹(Ω_E;C):Tr_Γ_E u=0}.

The anti-dual V_E* uses the full H¹ norm. Let T_R be the COMPLETE
outgoing sphere DtN, with every spherical-harmonic multiplier
k(h_l^(1))'(kR)/h_l^(1)(kR), l=0,1,... . Define

 <A_E,0 u,v>=∫_Ω_E(∇u·∇bar v-k²u bar v)
                         -<T_R Tr_R u,Tr_R v>,
 ℓ_E(v)=<∂r p-T_R(p|S_R),Tr_R v>.

Choose actual finite upper bounds K_E≥||A_E,0^-1||. They are supplied
by native ac6, its complete-inverse proof, and native affc6ad13adab66d
§8. In particular the inner bound may be

 K_D=C_n[1+2/(k g_K t_h²)],  t_h=h³ exp(-μ_ch/h),

where C_n,g_K>0 and μ_ch>0 are the same fixed-design constants in
that accepted construction. This is the full weak inverse, not its
three-mode matrix. K_B can be the actual fixed torus bound in ac6.

Keep the unchanged master observations

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C).

The second entry is the full complex FF4. These are squared-sum norms,
with every Cartesian derivative through order two once in the volume
term and the usual function, covariant-gradient and covariant-Hessian
terms on the sphere. There is no new observer, weight or incident field.
For an outgoing field v, Obs v is its restriction to the indicated
annulus together with its full FF4 coefficient F_v. For individual
total fields use their scattered fields U_E-p; p cancels in residuals.
Ambient derivative tensor norms are Euclidean multilinear operator
norms. C^j norms are maxima over derivative orders zero through j,
using induced covariant derivatives on fixed walls and ordinary
derivatives in the specified finite charts.

## Finite reference margins and the independent budget

Take certified positive lower bounds r_E≤min(L,reach(Γ_E)); for D*
native be009316fe50f7a8/affc give r_D≥c_n h²/k after reducing c_n,
and the torus has its fixed positive bound. Use a radius below the
native certified normal tubular radius as well: the normal-coordinate
map is injective for |s|<r_E. A reach bound means unique nearest-point
projection at every Euclidean distance less than r_E.
Take g0>0 with dist(closure D*,∂B0)≥g0 (one may use the native δ).
Take b_E>0 with dist(closure E*,R³\B_(44/k))≥b_E.

For each of the finitely many marked inner channels choose its actual
compact core curve in the connected fluid, including its mouth passage,
and a certified c_a>0 such that every ball of radius c_a centered on
that core lies in the fluid. Positive native tube/mouth margins give
such markings; one may shrink the native c_n h/k bound. In this
proposition a channel scale is this Euclidean fluid-clearance radius,
not the assertion that a moving channel stays circular. All reference
channel charts are also marked and transported.

Set C_A=40(1+k²), and, independently for E=D,B, set

 η_E=min{1/16, g0/(8L), b_E/(4L), 1/(4 C_A K_E)}.       (S1)

The conservative constant C_A is for Euclidean operator norms and the
displayed full H¹ norm; P §4 checks its coefficient bound. Thus an
inner inverse does not restrict an outer-only displacement.

For a real vector field v on R³ define the dimensionless seminorm

 |v|_j=max_(0≤i≤j) L^(i-1) ||D^i v||_∞.               (S2)

For each integer l≥0 and each E=D,B, SUPPLY a piecewise C¹-in-t,
spatially C∞ real path w_E,l(t,x), 0≤t≤1, zero at t=0 and zero
for |x|≥44/k. All derivatives used are continuous up to each path
piece. Define its actual whole-path costs, not just endpoint costs,

 a_E,l,j=∫_0^1 |∂t w_E,l(t)|_j dt,
 A_E,j=Σ_(l≥0) a_E,l,j.

Zero-length pure coordinate regraphs are allowed; any physical motion
during one belongs to these costs. Assume precisely

 A_E,2≤η_E, and A_E,j<∞ for each fixed integer j≥3.     (S3)

The numbers for different j need not have any joint growth bound.
They need not be small, analytic, Gevrey, or bounded uniformly in j.
The paths need not be normal graphs in the original reference collar.

Put Ξ_E,l,t=I+w_E,l(t), Φ_E,0=I and

 Φ_E,l+1=Ξ_E,l,1∘Φ_E,l,
 E_l=Φ_E,l(E*), E_l,t=Ξ_E,l,t(E_l).                    (S4)

The D and B maps are independent; neither is applied to the other
material. The conclusion below proves they are diffeomorphisms and
that the complete physical problems exist throughout these paths.
After this identification, suppose the ORIGINAL endpoint residuals

 e_l=||Obs(U_B_l-U_D_l)||_X

satisfy e_l→0. This is a separate hypothesis on actual physical updates,
not a deduction from native first H, an old conormal, or a source model.

## Conditional endpoint conclusion

1. The maps Φ_E,l converge in every fixed C^j norm (for displacements
   on R³) to real C∞ global diffeomorphisms Φ_E,∞. The inverses converge
   in every fixed C^j norm as well. All path, inverse, normal, induced
   area and complete-wall coordinate costs are summable at every
   fixed order, with the finite recursive dictionary in the proof and its complete
   cost-dictionary appendix. Coordinate costs refer to the transported
   atlases and finite regraph representation constructed there.
   A finite number of normal regraphs suffices to represent the whole
   path including its tail; their reference changes have finite paid
   C^j norms and inverse norms. No original tiny tubular radius is
   imposed as a global displacement bound.

2. The limit E_∞=Φ_E,∞(E*) is legal CB. At every intermediate path
   state and at the limit,

   reach(∂E)≥r_E/2,
   every marked D-channel clearance≥c_a/2,
   dist(closure D,∂B)≥3g0/4,
   closure D⊂B,
   dist(closure E,R³\B_(44/k))≥3b_E/4.                (S5)

   In particular D_∞ and B_∞ are distinct by their original positive
   separation, even if their topologies already distinguish them.
   All mouths and hidden fluid remain in their own exterior domains.

3. Let A_E,l be the complete operator on the SAME fixed V_E obtained
   by pulling back through Φ_E,l. Then

   ||A_E,l^-1||≤2K_E, including every path state and the limit. (S6)

   This is derived from (S3), not a uniform-inverse input. The original
   load is exactly ℓ_E at every state. The pulled fields converge in
   H¹(Ω_E) and in every finite Sobolev order on smaller complete-wall
   collars, with zero whole-wall traces. Their physical scalar
   conormals, normals and physical area densities converge in every
   fixed C^j wall norm. The limits are the actual sound-soft solutions
   for the original p on the entire own exterior of E_∞, with the full
   outgoing condition. Both individual full observations converge in
   Yplus, hence in X. This trace/PDE passage is proved independently
   of e_l→0; X convergence alone is not used to infer wall traces.

4. The limiting full complex far fields satisfy

              F_D_∞(ω;d,k)=F_B_∞(ω;d,k) for all ω∈S². (S7)

   In fact U_D_∞=U_B_∞ throughout G_B_∞. Thus this would be an exact
   separated original-CB counterpair if the supplied trajectory existed.

## Transparent rate input and the remaining control obligation

For example, (S3) follows if actual full-path costs satisfy, with fixed
0<q<1 and, separately for each E and each fixed j, finite C_E,j and
α_E,j>0,

 e_l≤q^l e0,  a_E,l,j≤C_E,j e_l^(α_E,j),
 C_E,2 e0^(α_E,2)/(1-q^(α_E,2))≤η_E.                 (S8)

For j>2 only the finite geometric-series value is required; there is
no intersection of smallness conditions over all j. The constants must
bound the actual updated whole-wall paths on the same n,h instance.
Neither native ac6 nor this proposition supplies C_E,j, α_E,j, the
trajectory, its residual law, or the low-order inequality in (S8).
The actual e0 cannot be replaced by selecting a new seed after first H.

Actual q-zero charts are NOT needed for this endpoint conversion.
If a future algorithm needs the original marked q charts, P §7 gives
an additional finite C6 total-smallness test using the actual native
C¹ conormal margins. It supplies only those charts; it does not renew
the control angle, phase profile membership, retuning equations, deep
continuation, or a Gevrey input ball.

Finitely many coordinate regraphs cause no new inverse hypothesis,
because the PDE is kept on V_E. A physical finite corridor that leaves
the budgets (S1)–(S3) is extra input: its complete maps, positive
geometry, gap, original residual maximum and complete inverse prices
must be paid, and the tail must be recentered at its actual endpoint.
P §8 states exactly which constants then require new certification.
This is not an existence or affordability assertion for such a corridor.

No analytic endpoint condition is imposed. Under native
c9b870abbc056ca4, a limit reference in its specified strong analytic
near-sphere class cannot satisfy all these hypotheses with positive
separation and e_l→0. Native 710f3a7e2925744b explicitly allows a local
descent while that endpoint is excluded. The present sufficient
conversion preserves that countercheck: the unproved premise is the
joint trajectory, not merely the smallness of its initial residual.


# Proof of the conditional endpoint conversion

One whole internal proof for the round-33 native consumer. The final
corrected R31 mathematical argument is retained in full; its author
status is recorded in the frozen source, not used as a predecessor.
All notation is defined in the statement or below.

## 0. What is inherited and what is being proved

The reference is the same finite positive-scale member in native
ac6edaca56e3ddfa, not a limiting housing or a fresh approximation.
That fact supplies actual D*, B0, strict gap, complete fields and
finite complete inverses; be009316fe50f7a8 §9 and affc6ad13adab66d §8
provide its positive channel/reach margins and full inner inverse.
Native 9c6765dbbdd8695f Part I §0 and Part II supply the full outgoing
weak formulation and the fixed-chart Dirichlet regularity mechanism.
We reproduce the estimates needed for the limit below. No conclusion
from an unverified R18/R21/R27/R29 author packet is a predecessor.

The costs and residual convergence in S3–S4 are independent hypotheses
on a supplied trajectory. Establishing them for useful physical real
controls is the unresolved research problem. This proof never selects
a control by assuming that its desired limiting pair already exists.

## 1. Composition, inverse and convergence from the actual costs

Fix E for this section and suppress its subscript. Use dimensionless
coordinates z=x/L. Then φ_l(z)=Φ_l(Lz)/L and
v_l(t,z)=w_l(t,Lz)/L have ordinary C^j displacement norms bounded by
a_l,j. Write A_j=Σ_l a_l,j. In particular a_l,1≤A_2≤η≤1/16.
At every t, ||Dv_l(t)||∞≤a_l,1. For a prescribed z', the equation
z=z'-v_l(t,z) is a contraction on complete R³. It has a unique fixed
point, so I+v_l(t) is globally invertible. Its differential is
invertible, its determinant is positive, and its inverse is smooth by
differentiating this equation. Thus every intermediate Ξ is a genuine
real ambient diffeomorphism. The supplied t path has the stated
whole-wall interpretation and need not be straight.

For dimensionless derivative norms let M_1=exp(A_1). The chain rule
and the inequalities ||D(I+v)||≤1+a_l,1 give

 ||Dφ_l,t||∞≤M_1,   ||Dφ_l,t-I||∞≤exp(A_1)-1,
 |φ_l,t(z)-φ_l,t(z')|≥m |z-z'|,
 m=exp(-2A_1).                                      (1.1)

For the lower estimate use |(I+v)x-(I+v)y|≥(1-a_l,1)|x-y|,
and log(1-u)≥-2u on [0,1/16]. The same bounds include partial steps.
The displacement satisfies ||φ_l,t-I||∞≤A_0.

Here is a finite recursion for every higher order. Let Π_j be the
set of partitions of {1,...,j}. In a partition π, its blocks are Q.
For j≥2 set

 M_j=exp(A_1) Σ_(π∈Π_j, |π|≥2)
                    A_|π| Π_(Q∈π) M_|Q|.            (1.2)

Every index |Q| on the right is less than j. This is a recursive
number, not an assumption of uniform differentiability. The partition
chain rule gives, with B_l,j=||D^j φ_l||∞,

 B_l+1,j≤(1+a_l,1)B_l,j
        +Σ_(π∈Π_j, |π|≥2) a_l,|π| Π_Q B_l,|Q|.

Iteration, starting with D^j I=0 for j≥2, and induction on j give
B_l,j≤M_j. For partial steps the same estimate uses the accumulated
partial integral in place of a_l,j. Since each A_j is finite, every
M_j is finite without any additional smallness condition.

Put B_0=1 and
B_j=Σ_(π∈Π_j) Π_Q M_|Q| for j≥1; enlarge each B_j to the maximum
through order j. Differentiating the actual path in t gives

 ∂t φ_l,t=(∂t v_l)∘φ_l,
 ∫_0^1 ||∂t φ_l,t||Cj dt≤B_j a_l,j.                 (1.3)

It follows that φ_l-I is Cauchy in every C^j norm on R³. Its limits
are the derivatives of one C∞ map φ∞: this follows first by integrating
first derivatives along straight segments, then inducting on j. All
displacements vanish outside |z|<44. Formula (1.1) passes to the
limit, and ||Dφ∞-I||<1/4. The contraction equation for φ∞=I+v∞
again proves surjectivity and a global inverse. We have thus constructed
the limiting diffeomorphism, rather than presupposing it.

For inverse derivatives let N_1=m^-1. Differentiating
φ∘ψ=I, where ψ=φ^-1, gives for j≥2

 D^jψ=-(Dφ∘ψ)^-1
       Σ_(π∈Π_j, |π|≥2)(D^|π|φ∘ψ)[D^|Q1|ψ,...],
 N_j=N_1 Σ_(π∈Π_j, |π|≥2) M_|π| Π_Q N_|Q|.         (1.4)

This proves uniform finite bounds at every fixed inverse order. The
zero-order displacement is bounded by A_0, since
ψ-I=-(φ-I)∘ψ. Its first derivative is controlled by (1.1).

Inverse path costs are paid as well. Differentiate φ_t∘ψ_t=I:

 ∂t ψ_t=-(Dφ_t∘ψ_t)^-1 (∂t φ_t∘ψ_t).               (1.5)

Equivalently Dψ_t appears as the first factor. Through j derivatives,
the product/partition formulas bound the right side by
I_j ||∂t v_l||Cj, where I_j is an explicit finite product sum of
M_i,N_i for i≤j+1 (and the corresponding one-step inverse bounds,
obtained from the same recursion with a_l,i≤A_i). Consequently

 Σ_l ∫ ||∂t ψ_l,t||Cj dt≤I_j A_j<∞.                 (1.6)

The extra derivative j+1 here is part of the constant, whose finiteness
was proved by (1.2)–(1.4); it is not an extra smallness hypothesis.
Inverse C^j limits agree with φ∞^-1 by taking limits in the inverse
identities. Restoring x coordinates gives the statement's first
conclusion. Derivative order i carries L^(1-i); the maximum physical
Cj norm therefore uses max_(0≤i≤j) L^(1-i) B_i in (1.3), and the
corresponding maximum with I_i in (1.6).

## 2. Quantitative complete geometry, gap and channel retention

Because each entire material is the image of its entire reference
under a global diffeomorphism, it is nonempty, bounded, open and
path-connected. Its complete boundary is exactly the image of the
reference boundary: compactness, connectedness, embeddedness and
smoothness follow. A local graph separates its original material and
fluid sides; the image diffeomorphism preserves these sides. Also
R³\closure(Φ(E*))=Φ(R³\closure E*), so the complete own exterior is
connected. This includes all previously hidden fluid and mouth walls.
These statements apply to Φ∞ itself, not only to approximants.

We give a global reach estimate to avoid confusing bounded curvature
with normal injectivity. Let Γ be a compact reference wall of reach
at least r≤L. For any y,z∈Γ and either oriented reference normal,

 |ν(y)·(z-y)|≤|z-y|²/(2r).                            (2.1)

To see this, use the certified reference normal-tube injectivity
included in S. A nearest wall point z to y±tν(y), t<r, has distance
at most t and is a critical point of squared distance. Thus that
point also has normal coordinates (z,s) with |s|≤t<r. Injectivity
forces z=y. The tangent open ball therefore contains no wall point.
Expanding squared distance to y±tν(y) and taking t↑r proves (2.1).

Let Φ have upper Lipschitz bound M, lower bound m, derivative inverse
bound β≤m^-1 and Hessian norm H. Its transformed normal is

 ν'(Φy)=F(y)^-Tν(y)/a(y),
 F=DΦ, a=|F^-Tν|, 1/a≤M.                            (2.2)

Taylor's integral formula on the ambient straight segment gives
Φz-Φy=F(y)(z-y)+R, |R|≤H|z-y|²/2. Therefore

 |ν'(Φy)·(Φz-Φy)|
 ≤M(r^-1+βH)|z-y|²/2
 ≤[M(r^-1+βH)/(2m²)]|Φz-Φy|².                        (2.3)

If a smooth compact embedded surface satisfies the last chord-normal
inequality with coefficient 1/(2r'), its reach is at least r'.
Indeed, if x had two distinct nearest points y,z at distance t<r',
stationarity makes x-y normal to the wall at y and
|x-z|²-|x-y|²=|z-y|²-2(x-y)·(z-y)
≥(1-t/r')|z-y|²>0, a contradiction. A nearest point exists by
compactness. This proves the claimed implication directly.

The same inequality shows directly that y+sν'(y) has unique nearest
point y whenever |s|<r': the displayed distance difference is then
strictly positive for every other z. Taking its second-order expansion
along a tangent curve bounds every principal curvature by 1/r'. Thus
the normal tube used below is globally injective, with invertible
differential for |s|<r'/2; its smooth inverse follows in local charts.

The second-derivative composition recursion, or (1.2) for j=2, gives
in physical coordinates H≤L^-1 exp(3A_1) A_2. Substitution in (2.3)
with M=exp(A_1), β≤exp(2A_1) yields

 reach(ΦΓ)≥ r exp(-5η)/(1+exp(5η)η r/L) ≥r/2,          (2.4)

for η≤1/16. The final inequality follows, for example, from
exp(5/16)<3/2: numerator exceeds 2/3 and denominator is at most
1+3/32<4/3. All nonlocal wall pairs were included in (2.3).
Tiny initial reach is retained proportionally; it is not a bound on
the absolute displacement of the whole obstacle.

For a marked core point z in fluid with B_(c_a)(z) in fluid, the
global lower Lipschitz bound implies

 B_(m c_a)(Φz)⊂Φ(B_(c_a)(z))⊂G_Φ(D*).                (2.5)

For the first inclusion, apply the inverse Lipschitz bound to any
point in the ball. Thus the transported core is still a connected
fluid passage with clearance ≥exp(-2η_D)c_a>c_a/2. Its prescribed
mouth and tube charts are the actual images, with differential and
inverse costs from §1. No added cavity, closing mouth, or h→0 is used.

For independent D and B maps, the global displacement estimates give

 dist(Φ_D closure D*,Φ_B ∂B0)
 ≥g0-L(A_D,0+A_B,0)≥3g0/4.                            (2.6)

This holds on the whole product of path parameters, not merely when
the two paths have identical time labels. They start strictly nested.
A point of the continuously moving D cannot cross the continuously
moving boundary of B, by (2.6). Equivalently apply Φ_B^-1 to each
continuous inner-point trajectory: its membership in B0 cannot change
without hitting ∂B0. This proves containment throughout and at the
limit. Formula (2.6) proves strict distinction even when topology does
not. Finally ||Φ_E-I||∞≤L A_E,0≤b_E/4 preserves the clearance
3b_E/4 to the sphere of radius 44/k. All maps fix the sphere R=45/k
and a full neighborhood of it.

## 3. Real normal/area transport and finitely many paid regraphs

On each fixed complete reference wall, (2.2) and the area formula are

 ν_l∘Φ_l=F_l^-Tν*/|F_l^-Tν*|,
 Jsurf_l=det(F_l)|F_l^-Tν*|.                          (3.1)

The area factor is positive. Its bounds m²≤Jsurf≤M_1² follow by
applying F to an orthonormal tangent parallelogram. Thus reciprocal
area derivatives are controlled by differentiating Jsurf·Jsurf^-1=1.
Differentiating (3.1), finite matrix products and normalization show
that C^j normal, metric, area and reciprocal-area path costs are at
most Narea_E,j a_E,l,j+1. Narea_E,j is a finite product sum depending
on the fixed reference wall through order j+1, M_i,N_i through order
j+1 and the positive lower bounds for a and Jsurf. Summing gives
finite total cost. This is actual physical area, not a flat reference
mean or a scalar-normal Jacobian substitution.

We also justify the regraph assertion without claiming that all motion
fits a graph over the initial rounded wall. Use the uniform reach
r'=r_E/2 from (2.4). The actual accumulated maps and inverses have
bounded C² norms by (1.2)–(1.4). Starting at any wall along the path,
its normal tube of radius r'/2 has smooth projection π and signed
normal coordinate s. Differentiate the tube map y+sν(y): its tangent
differential is I+sDν, which is invertible on |s|<r'/2; together with
the normal direction this supplies a positive differential bound.
Higher derivatives of π and s follow by the inverse recursion (1.4)
in a finite transported wall atlas. The constants at each fixed order
are uniformly finite, from r', the reference atlas, and M_i,N_i.

There is a uniform positive γ_E such that whenever the ambient
relative displacement between two points of the path has physical
C0 norm <Lγ_E and dimensionless C1 norm <γ_E, the later whole wall
is a single normal graph over the earlier wall. Here is a quantitative
way to choose it. Take finite smaller transported coordinate disks,
a positive minimum differential singular value σ and a positive
separation d between pairs outside their local diagonal neighborhoods.
Their uniform lower bounds follow from the fixed finite atlas and
(1.1); the normal-tube derivative bounds give finite constants Cπ.
Choose γ_E so that

 Lγ_E<min(r'/8,d/8),  Cπ(1+L/r')γ_E<σ/16.             (3.2)

The map K=π∘H restricted to the earlier wall, with H the relative
ambient map, is then close to identity in each chart and has
invertible differential. In a smaller convex chart integrate the
differential perturbation to prove injectivity; pairs outside these
charts cannot collide by the d margin. Its image is open by the
local inverse and closed by compactness, so equals the connected
earlier wall. Thus K has a global smooth inverse. The actual graph is

 h=s∘H∘K^-1, with new parametrization H∘K^-1.          (3.3)

All derivative and inverse prices of K, h and K^-1 are the ordinary
partition/product/inverse sums already displayed, applied also to π,s.
In particular each fixed-order price is finite, with no analytic norm.

For completeness the number of reference changes can be finite.
Let Vpath_E be the total dimensionless C1 path variation measured in
relative ambient coordinates. Equations (1.3),(1.5) and the uniform
C² bounds give Vpath_E≤Crel_E A_E,1<∞, where Crel_E is a finite
product sum in M_1,M_2,N_1,N_2. Partition accumulated variation
into intervals of length at most γ_E/2, subdividing a macro path
in t if necessary. At most 1+ceil(2Vpath_E/γ_E) intervals are needed.
If infinitely many updates remain, choose the final reference after
the remaining variation is less than γ_E/2; all that tail fits its
last graph. No zero-length pathological final partition is needed.

Equations (3.2)–(3.3) give actual prices for each of these finitely
many regraphs. For every fixed j their path variation within a block
is bounded by Creg_E,j a_E,l,j+3, with Creg_E,j obtained from the
fixed projection/inverse formulas and map bounds through j+4. The
conservative extra orders include normal and projection derivatives.
They are available from S3 and need only be finite. The finitely many
reference-coordinate changes have finite C^j and inverse costs too.
If instead the controller supplies its own finite regraphs, it must
include these actual coordinate maps and inverse prices; the physical
composite Φ, rather than the relabeled height alone, is compared in S3.

## 4. Complete fixed-space weak inverse and the unchanged plane load

Put F=DΦ_E,l, J=det F and M=JF^-1F^-T, throughout Ω_E, including
all its narrow fluid passages and hidden regions. Pullback gives

 <A_E,l u,v>=∫_Ω_E(M∇u·∇bar v-k²J u bar v)
                         -<T_R Tr_R u,Tr_R v>.         (4.1)

The sole right side is ℓ_E of S. It is exactly fixed because Φ is
the identity near S_R. In particular p is not replaced by a freely
chosen field or a new source. The pulled TOTAL field has zero inner
trace; its outgoing condition applies to its physical difference from
p. There is no assertion that p∘Φ=p in the moving interior.

Here is the explicit coefficient comparison. On ||F-I||≤1/4,
||F||≤5/4, ||F^-1||≤4/3 and 0<J≤125/64. For a matrix direction H,

 DJ[F]H=J tr(F^-1H),
 D(F^-1)[H]=-F^-1HF^-1.

Thus |DJ[H]|≤8||H|| and ||DM[H]||≤32||H||: the latter is bounded
by 8(4/3)²+2(125/64)(4/3)³<32. Integrating on a matrix segment
inside this convex ball gives, with the displayed H¹ norms,

 ||A(Φ)-A(Ψ)||_(V_E→V_E*)
 ≤C_A ||DΦ-DΨ||∞,  C_A=40(1+k²).                     (4.2)

The sphere term cancels exactly. No sphere mode or inner wall is
omitted. In particular, by (1.1) and S1–S3,

 ||A_E,0^-1(A_E,l-A_E,0)||
 ≤K_E C_A(exp(A_E,1)-1)≤2K_E C_A η_E≤1/2.              (4.3)

The Neumann series proves ||A_E,l^-1||≤2K_E. Since Φ_l→Φ∞ in C1,
(4.2) applies at the limiting coefficients and the same series gives
the inverse there. This proves S6 without assuming a limiting PDE or
a uniform inverse along the future path. For the pair the operator
is the direct sum of the two complete operators. Each has its OWN
criterion (4.3); when D is fixed its perturbation is exactly zero.

The matrix expressions are uniformly elliptic: for all real ξ,
Mξ·ξ=J|F^-Tξ|² has a positive lower bound determined by m and M_1.
For every finite i its W^(i,∞) norm is finite and its differences
converge to zero, because it is a finite rational expression in F
away from det F=0 and §1 gives all finite derivative convergence.

Define u_E,l=A_E,l^-1 ℓ_E and u_E,∞=A_E,∞^-1 ℓ_E. The inverse
identity gives

 ||u_E,l-u_E,m||H1
 ≤4K_E² C_A ||ℓ_E|| ||DΦ_E,l-DΦ_E,m||∞.               (4.4)

In particular the fields converge in the same H¹(Ω_E) space. Their
zero trace on the ENTIRE Γ_E passes to the limit by the continuous
trace map. This is the first essential trace conclusion; observations
far outside the bodies were not used to obtain it.

The reference inverse in native 9c Part I §0 is the complete outgoing
one: its sphere multipliers have positive imaginary part and their
large-order asymptotic gives a Fredholm index-zero form. A zero-wall
null vector has zero outer trace by the imaginary-part identity, hence
zero full outgoing extension and, by connected-fluid continuation,
is zero. This construction imposes no interior-eigenfrequency or
shell-nonresonance condition. Its inverse, rather than a cavity Schur
block alone, is exactly the object carried by K_E in (4.3).

## 5. Whole-wall regularity, physical conormal and the actual limit PDE

Use fixed nested collars of the COMPLETE Γ_E in Ω_E. They include
every mouth, tube wall and hidden-fluid wall; their finite atlas and
positive widths belong to the actual h>0 reference. For each finite
integer s≥2, the fixed-chart Dirichlet estimate is

 ||z||H^s(W0)≤C_s[||L_l z||H^(s-2)(W1)+||z||H1(Ω_E)],
 L_l=div(M_l∇·)+k²J_l, Tr_Γ_E z=0.                   (5.1)

The constant depends on the fixed charts, collar separations,
ellipticity and finitely many W^(s-1,∞) coefficient bounds. All are
uniformly finite here by §§1 and 4; they need not be small.

To recall the mechanism precisely, flatten the wall by a fixed smooth
chart. Tangential difference quotients of a cutoff weak equation,
tested against their opposite difference quotients, control second
derivatives with a tangential index. Commutators contain first
coefficient derivatives times already controlled gradients; Cauchy's
inequality absorbs a fixed fraction of the elliptic term. The equation

 M_33 ∂33 z=f-Σ_((i,j)≠(3,3)) M_ij ∂ij z
              -Σ_(i,j)(∂i M_ij)∂j z-k²J z

recovers the second normal derivative because M_33 has a positive
lower bound in the flattened coordinates. Iterate tangential
differentiation, using smaller cutoffs, and then differentiate this
identity to recover the highest pure normal derivative. At order s,
the coefficient derivatives needed are at most s-1 and the source
derivatives at most s-2. Terms from cutoffs are controlled on the
larger collar, ultimately by H¹. Interior charts use the same energy
argument without a boundary face. A finite cover yields (5.1), first
for weak solutions via difference quotients, then for all indicated
derivatives. This is the native 9c fixed-chart proof, now with the
finite bounds supplied by the trajectory, not an analytic assumption.

Apply (5.1) to L_l u_l=0, using (4.4) for uniform H¹ bounds. Every
fixed H^s collar norm is uniformly finite. For differences use

 L_l(u_l-u_m)=-(L_l-L_m)u_m, Tr_Γ_E(u_l-u_m)=0.        (5.2)

The finite Leibniz formula bounds the H^(s-2) norm of the right side
by C ||(M_l-M_m,J_l-J_m)||W^(s-1,∞) ||u_m||H^s(W1).
Uniform H^s on the larger collar follows by applying (5.1) one collar
outwards. It follows from (4.4), (5.1) and coefficient convergence
that u_l is Cauchy in every H^s on each smaller complete-wall collar.
There is no inference of strong traces from a physical zero-extension
H¹ limit without this PDE argument.

The actual material normal and scalar conormal obey

 ν_l∘Φ_l=F_l^-Tν*/a_l, a_l=|F_l^-Tν*|,
 q_l∘Φ_l=a_l ∂ν* u_l.                               (5.3)

The second identity follows since ∇u_l is normal on its zero-trace
wall and ∇U_l∘Φ_l=F_l^-T∇u_l. It has no surface Jacobian. Any
boundary integral still uses Jsurf_l in (3.1). Trace H^s to the first
derivative gives H^(s-3/2)(Γ_E), which embeds in C^j when s>j+5/2.
Taking s=j+4 is sufficient. Thus (5.2) and (5.3) prove C^j convergence
of the actual conormals for every fixed j. The same difference
estimates along each path, with the differentiated coefficients,
give a conservative total field/conormal price Cfield_E,j a_E,l,j+6.
The finite constant includes K_E, ℓ_E, the full collar atlas and
M_i,N_i through the finitely many orders used. Summability follows.

The coefficient time-derivative prices can also be read directly:
∂t F_l,t=(D∂t w_l composed with Φ_l)DΦ_l. Its r spatial derivatives
are finite partition sums using Φ_l through order r+1 and ∂t w_l
through order r+1. Differentiating det F and F^-1 gives a polynomial
Q_r in those derivative bounds and the inverse-differential bound.
Combining these Q_r, (5.1), 2K_E and ||ℓ_E|| specifies the constants
below; no unknown future field norm is substituted for a coefficient
bound.

Set U_E,∞=u_E,∞∘Φ_E,∞^-1 on Φ_E,∞(Ω_E). Change variables in
the weak equation (4.1). This proves (Δ+k²)U_E,∞=0 throughout that
physical fluid, with zero complete wall trace. The scalar coefficient
is again one; the transformed coefficients disappear under this actual
real change of coordinates. Near S_R the map is the identity, so

 ∂r(U_E,∞-p)=T_R[(U_E,∞-p)|S_R].                     (5.4)

Outside S_R define U_E,∞ as p plus the full outgoing sphere solution
with trace (u_E,∞-p)|S_R. This matches both value and conormal in
(5.4). The weak gluing identity has no
surface source because those traces agree. This gives the homogeneous
Helmholtz equation throughout the ENTIRE own exterior. The extension
has the Sommerfeld condition. Smoothness up to the complete wall
follows from (5.1), and the standard physical uniqueness argument in
the cited complete inverse identifies it as the actual scattering
solution for p. Hidden fluid was never filled with another field.

## 6. Fixed strong observations, full FF4 and exact equality

Let g be the outgoing trace on S_R and h=T_Rg. The exterior sphere
representation is the double layer of g minus the single layer of h,
with G_k(x,z)=exp(ik|x-z|)/(4π|x-z|) and the normal outward from the
ball. Every volume kernel derivative through order two is smooth on
the separated set {46/k≤|x|≤54/k}×S_R, whose separation is ≥1/k.
The trace distributions g∈H1/2 and h∈H-1/2 pair continuously with
these smooth kernels. The full FF4 kernels are exp(-ikω·z) and their
normal derivatives. Their first two covariant ω derivatives have
uniform finite dual Sobolev norms on the compact sphere. Integration
therefore gives a finite constant Cobs_E (including the fixed
V_E→H1/2(S_R) trace norm) with

 ||Obs(v)||Yplus≤Cobs_E ||v||H1(Ω_E)                  (6.1)

for outgoing differences represented by their traces. No angular
sampling or mode truncation occurs. The factor 4π is accounted for
by the stated G_k and FF4 definitions. This is the same observation
map used in native ac6 §5.3.

Apply (6.1) to differences of the pulled solutions: their values on
S_R are the actual physical values, because all maps fix it. Equations
(4.4)–(6.1) show convergence of each individual scattered observation
to that of E_∞ in Yplus. The physical p is identical and cancels in
every difference. In particular the limiting difference of the two
observations is the X limit of the original residuals. The independent
assumption e_l→0 now gives F_D_∞-F_B_∞=0 in H²(S²). These far fields
are smooth by the same representation, hence agree at every direction.

Likewise U_B_∞-U_D_∞=0 on the open observation annulus. Their difference
solves constant-coefficient Helmholtz on connected G_B_∞, since the
inner body is strictly contained in B_∞. Analytic unique continuation
on this actual fluid gives equality throughout G_B_∞. The positive
gap also makes U_D_∞ smooth near ∂B_∞, so its trace there equals zero.
This last statement follows from the already constructed physical
limits; it is not an assumed boundarytrace limit from X alone.

There is also a full intermediate-residual allowance for control
workers. Equations (1.3),(4.4),(6.1) give

 max_t ||R_l,t||X≤e_l+Σ_(E=D,B) G_E a_E,l,1,
 G_E=4 Cobs_E K_E² C_A exp(η_E)||ℓ_E||.               (6.2)

This explicitly charges temporary motions and regraph-associated
physical motion against the residual before the macro update. A
pure coordinate change has zero physical contribution. Formula (6.2)
does not supply a final contraction. The actual ordinary shape
derivative, if a controller uses it, is
Obs[E_D(q_D f_D)-E_B(q_B f_B)], with
f_E=(∂t Φ_E∘Φ_E^-1)·ν_E, using the NEW actual fields and normals.

## 7. Finite low-order tests, all-order summability, and optional q charts

The independent budgets S3 involve just one small low-order norm on
each body. The composition/inverse recursions use finite A_j at each
higher order. Their constants grow with j in an unrestricted manner;
no common analytic radius or factorial majorant has entered. If S8
holds then

 A_E,j≤C_E,j e0^(α_E,j)/(1-q^(α_E,j))<∞               (7.1)

for every fixed j. Only j=2 must meet η_E. Thus even exponents tending
to zero and arbitrarily large finite high-order constants are allowed.
An infinite infimum of smallness thresholds is neither taken nor
needed. C_E,j is required to be uniform over the actual l trajectory;
mere finiteness of a different constant at each l would not suffice.

The original first-H seed has a specific e0 and specific K_D, channels
and gap. No argument here shows that its e0 obeys the low-order tests
with any feasible renewing control family. In particular an existence
of arbitrarily accurate seeds with changing n,h cannot pay (7.1) for
the frozen instance. This is precisely the remaining joint obligation.

For comparison, suppose an algorithm really requires the original
marked transverse q_D charts. Native ac6 §6 fixes finite value and
derivative margins ε_q>0 and a reference C6 radius ε_reg on which
the native 9c estimate gives

 ||q_Φ(D*)∘Φ-q_D*||C1≤C_q ||Φ-I||C6.                 (7.2)

All constants here include the actual inner inverse and fixed collars;
increase C_q to at least one if necessary.
On A_6≤1, (1.2)–(1.3), evaluated with A_i≤1 for 2≤i≤6 and
A_1≤1/16, give a finite explicit Ccmp_6 such that
sup ||Φ-I||C6≤Ccmp_6 A_6, with physical k factors restored.
It is therefore sufficient additionally to require

 A_D,6≤min{1, ε_reg/(2Ccmp_6),
                         ε_q/(2C_q Ccmp_6)}.         (7.3)

For each reference q chart with derivative Q'_0 at its zero, choose
the fixed small disk where ||DQ_0-Q'_0||≤λ*/4, with λ* the smallest
singular value of Q'_0. The native ε_q margins include derivative
perturbation <λ*/8 and value perturbation <λ*r*/16. Then
z↦z-(Q'_0)^-1Q(z) is a contraction on a smaller closed disk, with
derivative norm at most 3/8 and center displacement at most r*/16.
It gives a unique actual nearby zero and an injective q chart on a
smaller common disk. Higher inverse-chart and physical-area costs
follow from (1.4) and (3.1). This is a finite C6 preservation test,
not part of endpoint legality. Analogous tests can be imposed for any
other finitely many genuinely needed nondegenerate charts.

Preserving these charts does not preserve a Gevrey-s base ball,
the angle from the finite first-H rule, a chosen annular target's
range membership, or its affordable real control price. Nothing in
this proof silently restores those algorithmic assumptions. The
complete endpoint itself requires none of them.

## 8. Finite corridors, inverse inputs, and the near-sphere countercheck

Coordinate regraphing changes neither the physical object nor the
operator on V_E. Even after finitely many regraphs the entire map Φ
can be used in (4.1). If one elects to change the weak reference space,
the pullback between the two H¹ spaces and its anti-dual have finite
norms obtained from the map's Jacobian and inverse differential; those
conjugation factors must multiply the inverse price. Regraphing alone
does not justify discarding K_D.

A physically large finite corridor is different. If it leaves the
small-neighborhood condition (4.3), the reference K_E and mere
low-order geometric bounds no longer provide the displayed 2K_E
estimate. For a separately supplied, fully legal compact smooth path,
one can prove local inverse continuity at every path point from the
same coefficient calculation. Together with the complete outgoing
uniqueness/Fredholm argument, compactness then yields some finite
maximum along that particular path. A usable numerical or symbolic
upper certificate must come from actual inverses or a finite sequence
of paid Neumann neighborhoods and the coordinate conjugation factors.
The positive geometry by itself gives no stated universal price for
this larger class and no h-uniform price.

To attach a summable tail after such a corridor, first supply its
actual complete maps, all fixed-order costs, positive gap to preserve
distinction, marked channel and reach lower bounds, complete inverse
certificates, fixed support/observer clearances and original residual
maximum. Recenter at its actual terminal pair and evaluate S1 there;
all source labels still refer to the original finite construction,
and no new h or cavity is selected. This supplies a legitimate tail
application only if its inequalities are then established. If one
wants the same numerical fraction of the original gap along a large
corridor, that must be a separate paid corridor certificate. The
present theorem grants no such physical corridor.

Finally native c9b870abbc056ca4 gives singleton full-CB fibers for its
specified strong analytic neighborhood of each fixed sphere, against
arbitrary legal competitors. Native 710f3a7e2925744b shows that an
actual finite decrease can occur while a separated exact endpoint in
that reference class is excluded. If a supplied trajectory here also
had a limiting reference in that class, §§2,5,6 would contradict that
accepted uniqueness. Hence the trajectory hypotheses could not all
hold. A tiny e0, finite first return or q-zero chart is not claimed
to decide this. The actual ac6 reference is toroidal; no unnecessary
analytic endpoint restriction has been imposed to hide a reference
exclusion. There is no assertion that all other possible exclusion
theorems have been bypassed by the proposed future controls.

The conditional endpoint conversion follows. Producing the sequence
with simultaneous original-residual
decay and the stated actual whole-path budgets remains unproved.


## Complete actual-cost appendix

# Actual-cost dictionary for the control mechanisms

Complete cost appendix to this single conditional statement and proof.
Every symbol and norm below has that statement's meaning. Constants are
for the SAME frozen nativeac6 n,h*, not a uniform family of new seeds.

| Consumer quantity | Sufficient actual certificate | What it buys |
|---|---|---|
| Complete ambient increment | Real w_E,l(t) on all R³, zero outside 44/k; a_E,l,j=integral of its scaled Cj time-derivative norm | Charges the full path, all active walls, mouths, rounding and hidden-fluid boundary |
| Small geometric total | A_E,2≤1/16 | Bi-Lipschitz constants between exp(-2A_E,1) and exp(A_E,1); reach≥r_E/2; channel clearance≥c_a/2 |
| Original-gap reserve | L(A_D,0+A_B,0)≤g0/4 | Strict nesting and final gap≥3g0/4, independently of any topological distinction |
| Support reserve | L A_E,0≤b_E/4 | Same fixed sphere, annuli, full angular observation and positive width |
| Complete inverse reserve | 2 C_A K_E A_E,1≤1/2, separately for D and B | Full fixed-space inverse≤2K_E; no inner cost on an outer-only perturbation |
| Convenient combined threshold | A_E,2≤η_E from S1 | The preceding finite low-order inequalities together |
| Higher derivatives | A_E,j<infinity for EACH fixed j | Explicit finite M_j,N_j by P1.2/P1.4; no uniform-in-j bound or smallness |
| Composed displacement/path Cj | ≤[max_(0≤i≤j) L^(1-i) B_i] a_E,l,j for the maximum Cj norm | Summable physical map costs on one original reference; each derivative order has its own length factor |
| Inverse-map/path Cj | ≤scaled I_j a_E,l,j; I_j uses M,N through j+1 | Summable inverse costs, not inferred merely from invertibility at each step |
| Normal, metric, area and reciprocal area Cj | ≤Narea_E,j a_E,l,j+1 | Correct transported material normal and physical surface area; positive area lower bound m² |
| Complete PDE/inverse H1 difference | ≤4K_E² C_A ||ell_E|| times ||DΦ-DΨ||∞ | Original load and zero complete-wall trace on the fixed V_E |
| Actual pulled field and q Cj path costs | ≤Cfield_E,j a_E,l,j+6 | Full-wall elliptic recursion and scalar q pullback, including all hidden fluid; finite extra orders are paid |
| Strong observation cost | ≤G_E a_E,l,1, G_E=4 Cobs_E K_E² C_A exp(η_E)||ell_E|| | The unchanged master Yplus and full FF4 H2; all angular modes |
| Whole macro residual maximum | ≤e_l+G_D a_D,l,1+G_B a_B,l,1 | Charges any temporary physical increase against the ORIGINAL pre-update residual |
| Normal regraphs | Finite blocks with relative C1 variation <γ_E/2; P3.2 projection thresholds | At most 1+ceil(2Vpath_E/γ_E) graph blocks; finite Cj transition/inverse prices, within-block variation ≤Creg_E,j a_E,l,j+3 |
| Optional original q-zero charts | Extra A_D,6 bound P7.3 using actual ε_q,C_q,ε_reg | Preserves those actual zeros/charts only; not needed for a legal endpoint |
| Residual convergence | Actual e_l→0, separately proved by controller | Turns the independently proved geometric/PDE limit into exact full FF4 equality |

The explicit low-order budgets are per-body. Replacing them by a single
bound involving max(K_D,K_B) would be sufficient but would unnecessarily
charge an outer-only mechanism for the resonant inner inverse. When D
moves, its full K_D reappears both in the allowed displacement and in
G_D; a three-mode Gram or a local exposed inverse cannot replace it.

## From normal controls to the charged ambient costs

If a controller gives a real normal graph height f on a current ENTIRE
wall Γ, choose an actual two-sided collar width ρ below its reach/8,
its support clearance/8 and L/8. With signed normal coordinate s,
projection π and a fixed cutoff χ, its extension is

 H(x)=χ(s(x)/ρ) f(π(x)) ν(π(x)).

Its complete spatial Cj norm is at most E_Γ,j ||f||Cj, where
E_Γ,j is the finite product/partition coefficient sum from derivatives
of π,ν and χ(s/ρ) through j; the single differentiated f factor in
each term is bounded by ||f||Cj. Each cutoff derivative carries the actual
factor ρ^-i. All wall derivative and inverse-chart constants occur;
in a tiny rounded collar E_Γ,j can be large. For the path I+tH,
a_E,l,j=|H|_j, provided the paid low-order bound makes it invertible.
If Ξ1=I+H1 and Ξ2=I+H2, their actual composite displacement is
Ξ2 composed with Ξ1 minus I = H1+H2 composed with (I+H1).
Use P1's full partition rule, not the sum of two untransported heights.

For a time-dependent physical normal velocity, extend the CURRENT
velocity by the same construction in its current collar. The ambient
flow satisfies d_t Ξ=V_t composed with Ξ. Differentiate this identity:
its first derivative is bounded by exp(integral ||DV_t||), and each
higher derivative satisfies the partition recursion with highest term
DV_t D^jΞ and lower terms D^r V_t times products of lower Ξ derivatives.
Integrating those inequalities produces the actual a_E,l,j used above.
One must pay this extension/flow price before applying an estimate for
a surface profile. A finite Cj surface number by itself is not the
already-composed ambient cost in S3.

For a physical parameter adjustment or retuning, give its actual
ambient path and charge it in the same way. S3 does not assert that
the old source coordinates or six root equations continue to describe
an independently deformed body. Any further use of those formulas
requires their actual hypotheses and prices separately.

## Rate package and what still has to be delivered

One transparent sufficient package is e_l≤q^l e0 and
a_E,l,j≤C_E,j e_l^α_E,j, α_E,j>0. At each fixed j the total is
C_E,j e0^α_E,j/(1-q^α_E,j). Only its j=2 value must be ≤η_E.
Constants for higher j may grow arbitrarily; they must be finite and
valid uniformly in l. A supplied damping law with e_l→0 can replace
the geometric rate, but its own actual cost series must still converge.
Positive damping alone is no such certificate.

The control workers still owe an actual renewing family, its full
current target/real-control membership and price, its original residual
decay, and the simultaneous low-order allowance on the accepted seed.
This packet establishes no favorable angle, feasible next direction,
deep continuation W, or actual residual estimate. A known exact-endpoint
exclusion rules out a proposed trajectory satisfying all the hypotheses;
it is not removed by this conditional conversion.


# Whole consumer preflight

This is an author preflight, not native acceptance. The entire theorem
and proof have been checked, including the complete cost appendix.

The frozen reference is one actual ac6 finite n,h*>0 instance. All
constants refer to that instance. Original k,d, coefficient-one p,
full complex FF4, master X/Yplus, all walls and hidden fluid persist.

The dimensionless a_E,l,j charges the entire real ambient path.
Only A_E,2<=eta_E is small; every higher fixed A_E,j is finite.
The partition recursions construct forward and inverse C-infinity
limits. Constants in inverse path bounds may use an extra finite
derivative, which the same hypothesis supplies. No infinite collection
of smallness conditions or common analytic width is inserted.

The global chord-normal calculation includes nonlocal wall pairs,
retains reach r_E/2, and gives a genuine normal tube. Bilipschitz
images of fluid balls retain each marked channel's clearance c_a/2.
Independent displacement bounds retain nesting and gap 3g0/4.
The limiting global diffeomorphisms preserve all legal CB conditions.
Finite total relative C1 variation and uniform positive reach give
finitely many paid normal regraphs, including the tail.

Each full H1 zero-wall space is fixed on its original own exterior
inside R=45/k. All sphere DtN modes and the original plane load remain.
The explicit matrix derivatives prove C_A=40(1+k^2); the individual
eta_E bounds yield the Neumann inverse 2K_E. The inner complete
resonant bound and K_D squared forward price are retained, while
an absent inner motion contributes zero perturbation.

The fixed-space resolvent identity proves H1 convergence and full-wall
zero trace before observations are considered. Complete-wall collar
difference equations prove each fixed higher order and the physical
scalar q formula, separately from the surface Jacobian. Change of
variables and the full outgoing sphere extension construct the actual
limit scattering solutions. Separated sphere kernels then give both
individual Yplus limits. Only after these steps is e_l->0 used for
all-direction FF4 equality and equality throughout the outer exterior.

All finite Cj prices, physical length factors, normal/area reciprocals,
extension/cutoff/flow costs, complete PDE costs and macro residual
maximum are retained. The geometric-rate example requires constants
uniform in the actual step index and its low-order inequality on the
same seed. Optional q preservation is a separate finite C6 test.
No new source representation, retuning, phase eligibility or favorable
angle follows from it. Large physical corridors require their own
certificates. Accepted near-sphere reference exclusion is retained.

Documentary checks: the entire 25-entry original R31 manifest passed;
25 copied source files match originals; final GM evidence is exactly
WHOLE.md; every mathematical component occurs in that evidence;
four carrying statements/ordered predecessor snapshots and all six
proof excerpts match fresh native strings; the independent advice's
native hashes agree. SOURCE_BINDING.json records exact hashes.

Disposition: whole preflight clears at author level. Submit exactly
one complete consumer with the six ordered native predecessors and
empty external_refs. No result is treated as accepted before the
terminal receipt. No automatic repair, retry or successor is permitted.


# R33 exact source and reading ledger

Execution backend: PHAROS. Reader: stage11r2a. This ledger records this
round's reading, not reading inherited from main or the independent adviser.

TASK.md and the entire PARALLEL24_COMMON.md and BUDGET_GATE_RELEASE.json
were read first. The R33 release supersedes the common file's historical
R32-only release. It authorizes at most one whole submission, no retry,
fragment, auxiliary gate or automatic successor. The previous price gate
is terminal. No model, account, actor, protected Goal or 2D action is taken.

Current direction read: the complete fixed PROBLEM.md, OPERATOR.md's
current capacity/activation opening, GUIDANCE.md lines 1–85, the complete
pinned PHAROS_LONG_TERM_TASK.md, relevant SOURCE_INDEX.md sections 1–3,
and the complete pinned READING_LEDGER.json. The entire activation
INTERFACE.md was read. Historical first-H status in the interface does
not override accepted ac6. An initial oversized aggregate read was not
counted as complete; the relevant passages were restored separately.

Entire final R31 packet read: S, P (all sections 0–8), COST_DICTIONARY,
RESULT, SOURCE_READINGS, SELF_AUDIT, CORRECTION_LEDGER, STATE_DELTA,
DEPENDENCY_GRAPH, ARTIFACTS, GM_BINDING, SOURCE_BINDING, REPORT_BINDING,
HANDOFF_GM, PRE_CORRECTION_GM_BINDING, CHECKSUMS and the complete natural
report worker_report/stage11r2a/20261023T101330Z.md. The four saved native
statement snapshots and all six proof excerpts were covered by fresh
native reading and exact byte/string comparisons. The superseded whole
GM payload was preserved and checked, not read as a second candidate.

The complete final native GM 8fadd07da15c0ce2 was freshly retrieved.
Its full evidence is exactly the final WHOLE.md, with no newline
normalization; its component coverage was checked. All 58,972 Unicode
characters are covered by the component reading. It remains author
evidence, not a mathematical predecessor. Source 2905679c1c2c3d3e is
the superseded physical-Cj bookkeeping version and is not the consumer.

The entire BUDGET_LIMIT_WHOLE_ADVICE.md was read, including its source,
native and hash ledger. Its READ_NATIVE_SOURCE_BINDINGS.json and
NATIVE_FIELD_HASHES.json were read and copied; fresh native hashes match.
Main receipt GM93cf1b27f76f2ba4 was read in full. Advice is ADVICE_ONLY;
main's receipt and the source's self-audit have no correctness authority.

| Direct native input | Fresh reading and exact use |
|---|---|
| ac6edaca56e3ddfa | Entire statement and ordered predecessors; complete proof §§5–6 [16359,29916), §9.1 [39639,43842). Actual one-time finite positive seed, full separate inverses, physical normal/area/observer calculus, actual q margins and priced inner motion. No infinite return inferred. |
| 9c6765dbbdd8695f | Entire statement and ordered predecessors; Part I §0 [7678,12187), Part II.1–II.2 [37349,49478) in full. Complete outgoing weak inverse, fixed original load and finite-order complete-wall elliptic mechanism. R33 reproduces the higher-order limit argument internally. |
| affc6ad13adab66d | Entire statement and ordered predecessors; complete proof §8 [31117,40023). Positive geometry, complete complementary-plus-resonant inverse, all walls/mouths, actual maps and finite regraphs at the fixed design. |
| be009316fe50f7a8 | Entire statement and ordered predecessors; complete proof §9 [43553,51545), through end. Actual same-body q charts and positive complete normal tube/channel/gap with exact nonuniformity limits. |
| c9b870abbc056ca4 | Entire statement and ordered predecessors. Only accepted strong analytic near-sphere singleton full-CB fiber conclusion is used; no proof or external ancestor is imported independently. |
| 710f3a7e2925744b | Entire statement and ordered predecessors, including D/E. Only finite-descent versus excluded-endpoint scope is used. No different body's q zeros are used as seed data. |

Intervals are zero-based Unicode-character half-open intervals in the
fresh native proof strings. Retrieval of the remaining proof text is
not reported as fresh reading. All four statement/predecessor snapshots
and all six saved excerpts match the fresh native records. Accepted
status comes from fact-graph membership despite historical author
headers in immutable native statements. The ordered direct predecessors
for this consumer are exactly PREDECESSORS.json. No external publication
is newly invoked: EXTERNAL_REFS.json is an explicit empty list.

Indexed fact_search and gm_search preceded preflight. They did not
return an already accepted cumulative-budget endpoint theorem; prior
finite results and old phase-control verification histories retain
their original scopes. No global-memory/fact/verifier store scan was
performed. Own recent local memory and R31/R32 natural-return notes
were recalled. No other worker's private memory was read.

The whole new consumer differs only as recorded in CORRECTION_LEDGER.
Its full argument and dictionary were checked against R31. Documentary
string assembly, exact comparisons and SHA-256 hashing are the only
machine calculations. No mathematical computation or literature search
was needed for this native-source consumer.

Skills used: query-memory and verify-proof, read at their exact
developer-provided SKILL.md paths. The one-call TASK restriction takes
precedence over the skill's ordinary retry workflow.


# R33 consumer changes and scope preservation

The source is the ENTIRE final corrected R31 object, GM8fadd07da15c0ce2,
not superseded GM2905679c1c2c3d3e. All original source bytes, including
the superseded payload, remain unchanged and are copied in sources/R31_FINAL.

1. Replace historical R31 author/no-gate headers in the NEW S/P/cost
   files with R33 consumer provenance. The source's author status is
   never promoted by this wording; only the native terminal receipt
   determines the new consumer's status.
2. Define Obs explicitly and specify the maximum Cj convention and
   Euclidean derivative tensor norms. Individual total-field observations
   use their scattered component; the same fixed p cancels in residuals.
   These spell out the original norms without changing them.
3. Replace the undefined standalone file label COSTS by an in-proof
   complete cost appendix. The ENTIRE original cost dictionary, including
   ambient extension, flows, retuning, macro residual maximum and the
   outstanding control obligation, is appended to the native proof.
4. Clarify that coordinate costs are those of the transported atlases
   and finite regraphs the proof constructs. Arbitrary redundant user
   reparameterizations are not required by the original existence claim.
5. In the normal-extension dictionary, make explicit that the coefficient
   E_Gamma,j is formed from collar/projection/normal/cutoff derivatives;
   the single differentiated f factor is bounded by ||f||Cj. This is the
   displayed product-rule estimate, with no new control hypothesis.
6. Preserve R31's already corrected physical maximum factor
   max_(0<=i<=j) L^(1-i)B_i, with its analogous inverse factor. No return
   to the superseded order-j-only length factor is allowed.

No substantive flaw requiring new assumptions was found in whole
preflight. No hypothesis or conclusion is removed, weakened or narrowed.
In particular the separate actual residual law remains a hypothesis;
the complete geometry, separate inverse thresholds, all-order sums,
map/inverse limits, full PDE/trace/conormal and FF4 conclusions remain.
The optional C6 q-chart test remains optional. Neither accepted ac6,
the accepted R32 price theorem nor deep-W fact b0 supplies a trajectory.


# R33 pre-gate result

The whole corrected R31 cumulative-geometry/PDE-limit consumer is ready
for its single authorized native submission. The complete original
conditional scope is preserved. No trajectory, renewal, exact distinct
CB pair or Goal completion is established by preparation or advice.

The missing input remains an actual renewing physical real-control
trajectory on the frozen seed, with original residual tending to zero,
per-body low-order total within eta_E, and every higher fixed-order
ambient path series finite. Gate acceptance, if returned, would verify
the endpoint conversion under those hypotheses, not supply that input.

Route worth continuing: yes, by applying this one interface to actual
trajectory/cost mechanisms. Further conditional restatements are not
the recommended next step. This bounded round returns after the one
terminal receipt and its complete natural report.


{
  "round": 33,
  "status": "WHOLE_PREFLIGHT_CLEARED_AWAITING_SINGLE_GATE",
  "source": "8fadd07da15c0ce2",
  "new_fact": null,
  "actual_trajectory_supplied": false,
  "renewal_proved": false,
  "exact_pair_proved": false,
  "maximum_native_calls": 1,
  "native_calls": 0,
  "retries": 0,
  "subagents": 0,
  "mathematical_computations": 0,
  "goal_actions": 0,
  "automatic_successor": false
}


flowchart TD
  A[ac6: actual finite positive seed and first H] --> C[R33 whole conditional endpoint consumer]
  B[affc and be009: complete inverse and positive geometry] --> C
  D[9c: fixed full outgoing inverse and complete-wall calculus] --> C
  U[c9b870 and 710: accepted endpoint countercheck] --> C
  I[Supplied residual-decaying trajectory with all actual path costs] --> C
  C --> L[Conditional distinct legal smooth limit and exact full FF4]
  I --> O[Actual occupancy remains unproved]
