# Complete C2 physical source and descent candidate

Author candidate, not accepted truth. Full statement, proof and source scope follow.

# BEGIN S.md
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,
t_h=h³exp(-μ/h), Aε=m²aε.
For each fixed ε and all sufficiently small h>0 there is a unique small
real s_h=O(h³) satisfying the exact equation Re Z_h(s_h)=t_h²Aε.
Define D_(h,ε)=T_(s_h)(k^(-1)Dhat_h).

This is a legal material with connected genus-zero boundary and connected
own fluid through a positive channel. Its actual field is for the same p.
For every compact K in S_L\{y} and each fixed integer j≥0,
∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.

Here exp_y denotes the Riemannian exponential map of S_L and a^sharp
is the metric-dual tangent vector to the covector a.
Choose an oriented orthonormal tangent frame (e1,e2) at y with
e1=a^sharp/|a|. The limiting conormal has two distinct transverse zeros
x_(ε,±)=exp_y(ε(±e2+o(1))) as ε→0. Its real Jacobian determinants in
these coordinates are |B|² ε^(-1)(∓3|a|+o(1)).
For the already fixed small ε, the actual finite-h conormal has a transverse
zero near each of these for all sufficiently small positive h. Their
patches can be chosen at distance >ε/4 from the whole mouth and rounding.
This asserts at least these two zeros, not a classification of all zeros.

## C. An independently paid non-spherical observation family

Fix one finite-h body from B. Choose a sphere S_ℛ sufficiently large that
|s_D|≤1/2 there. Set T0=U_D|S_ℛ and M0=∫S_ℛ|T0|²>0.
For all sufficiently small nonzero real δ, the full radial surfaces
Σδ={(ℛ+δ[(d·ω)²-1/3])ω:ω∈S²},
with bounded materials Eδ={rω:ω∈S², 0≤r<ℛ+δ[(d·ω)²-1/3]},
enclose D strictly, are legal non-spherical walls, and satisfy
E_(Σδ)(U_D|Σδ)<-M0/(2ℛ).
Thus A applies to this complete family. A remains valid for any other
legal enclosing Σ under its explicitly retained energy hypothesis.

## D. Endpoint scope, including accepted reference uniqueness

A gives one finite decrease with positive residual. It gives no lower
bound on the amount of decrease, no uniform inverse or Taylor remainder,
no summable geometric cost, and no convergent root construction.

Accepted fact_id c9b870abbc056ca4 states that for each fixed k>0,
d∈S², radius a0>0 and center c0∈R³ there are σ*>0 and η*>0
such that the material
{c0+rω:ω∈S², 0≤r<a0+F(ω)}
has singleton full same-p CB fiber among all legal competitors whenever
F is real on S², holomorphic on an open neighborhood in
Q={ω∈C³:ω·ω=1} of the closure of
Q_(σ*)={ω∈Q:|Im ω|<σ*},
and sup_(closure Q_(σ*))|F|<η*. The complex dot product here is bilinear;
vector absolute values use the Hermitian norm. Singleton fiber means
that equality of all complex FF4 values for the fixed coefficient-one
p forces equality of the two materials. We use a0=ℛ,c0=0.
This is a strong analytic norm, not the C∞ shape topology.

The polynomial Fδ(ω)=δ[(d·ω)²-1/3] is entire on that complex quadric and
satisfies sup|Fδ|≤|δ|(4/3+2σ*²). Hence δ in C can additionally be chosen
to place Eδ in this accepted neighborhood. For a fixed such Eδ there is
no distinct legal D compactly contained in Eδ with U_D|Σδ=0: exterior
uniqueness would imply the same full complex FF4 data and the accepted
fact would force D=Eδ. The competitor need not resemble a sphere.

More generally, a proposed convergent descent with legal limit bodies,
positive limiting separation, continuous convergence of the actual
fields at the limiting wall, residual tending to zero, and observation
limit in that covered strong analytic family is impossible. An arbitrary
smooth observation variation need not remain in the strong analytic
family. No claim is made about endpoints outside the accepted range.

On R² with real coordinates (x,y), the separate local diagnostic
functions g=(x²+y²)exp(ix), b=x, q=i b conjugate(g) have
Re(gq)=0 and db=d arg g away from its zero, but nonconstant b and zero
winding index. It is a smooth-function diagnostic only, with no claimed
Helmholtz or original-plane realization. It explains why nonflatness
cannot replace the real-rank-two source hypothesis.

## E. Combined physical conclusion

For every preassigned k>0 and d∈S², the specified construction, with
ε chosen first and h then chosen sufficiently small and strictly
positive, produces a legal actual material for the same unit plane p
whose material conormal has the two transverse zeros in B. For any
one such fixed body, the complete non-spherical observation walls in C
satisfy the independent energy hypothesis in A and have positive residual.
Consequently a fixed real smooth direction and every sufficiently small
positive step give a strict decrease of that full residual, which remains
positive, while both materials remain legal, strictly nested and distinct.
The full physical construction and the one-step consumer are asserted
together; no freely assigned source is a premise of this conclusion.

There is no assertion of an enclosing zero wall, an equal-FF4 pair,
a uniform iteration estimate or a convergent zero-residual construction.
The selected quadrupole family can satisfy the accepted restriction in D,
where a distinct separated exact root is impossible. General smooth
observation motions can leave that family. Endpoints outside the accepted
scope are neither promised nor excluded by this one finite decrease.

# END S.md

# BEGIN P.md
# Complete physical source and descent proof

Execution backend PHAROS. Worker stage11n, 2026-10-22.
One whole gate candidate. The statement is S.md.
The complete independent reconstruction of stage11a is carried internally
in Sections 1–10 below; its immutable original and the b18 original are
preserved separately. Statement-level norms and definitions are those
explicitly specified in this packet's S.md.
Every new assertion below is internal to this one candidate. The n27/n29
and b17/b18 manuscripts are provenance and objects audited, never accepted
predecessors. The native accepted inputs actually used are
2c98210dc59fde04 part 1, edce6d1507222d53 part 1, and
c9b870abbc056ca4 for the endpoint boundary only.

## 1. Fixed outgoing problems, notation, and the scalar cavity complement

We use bilinear forms without conjugation when defining the Schur scalar.
When deriving energy estimates we insert a conjugated test. All matrix
norms that might appear are operator norms; the constructed Schur object
is a scalar, so the rejected multidimensional Frobenius estimate is not
used.

For a sphere of radius Rcut the complete outgoing multiplier in degree l is
λ_l=k(h_l^(1))'(kRcut)/h_l^(1)(kRcut).
The j_l,y_l Wronskian gives nonzero denominators and
Im λ_l=1/(k Rcut² |h_l^(1)(kRcut)|²)>0.
The finite outgoing formula
h_l^(1)(z)=(-i)^(l+1)e^(iz)z^(-1)
 Σ_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j
follows by inserting the finite inverse-power ansatz in the radial ODE.
Its large-l expansion at fixed z, with fixed z derivatives, gives
λ_l=-(l+1)/Rcut+O((l+1)^(-1)).
One can obtain the uniform remainder by factoring the highest inverse
power: the remaining finite sum has coefficients (-iz)^m/m! times
Π_(a=0)^(m-1) 2(l-a)/(2l-a), which approach those of exp(-iz), with
O(1/l) error on fixed complex disks. Cauchy's formula gives the fixed
derivative estimates. The reciprocal outgoing denominators have
factorial decay.

Consequently the outgoing-minus-Laplace DtN is compact
H^(1/2)→H^(-1/2). On ambient H¹(B_Rcut),
Q(u)=∫|∇u|²-〈Λ_Lap u,conjugate(u)〉
controls ||u||_(H¹)²: otherwise a normalized sequence has vanishing
gradient and outer trace, and compact L² convergence makes its limit a
constant with zero trace, a contradiction. Mass and the outgoing
DtN correction are compact forms. Restrictions to closed zero-material
subspaces are therefore Fredholm of index zero. The imaginary energy
identity of a homogeneous outgoing zero-wall field sets every exterior
spherical coefficient to zero. Constant-coefficient unique continuation
then makes the field zero on its connected own fluid. This supplies the
fixed full outgoing inverse at every real k, including possible interior
Dirichlet eigenvalues. It also supplies full, untruncated far-field maps.

For the smoothed one-port material, mδ≤min and |mδ-min|≤δ follow from
concavity and the zero mean of the smoothing variables. Its partial
derivatives are nonnegative, sum to one, and involve only coordinates
within 2δ of the minimum. At separated minima the affine averaging leaves
the minimum unchanged. The cutoff part of Gtube prevents an opening at
the negative pole. In its transition zone the transverse squared distance
in the shell is bounded below independently of h, so it cannot be active.
Only one spherical constraint and the cylindrical constraint can be
simultaneously active. At each of their edges the spherical gradient has
a uniformly nonzero axial component and the cylindrical gradient is
transverse. No positive convex combination can vanish. Thus the complete
rounded zero level is a compact smooth embedded one-sided boundary.

For completeness, the unrounded shell is the product of an interval
with a sphere minus one disk. Angular radial changes in a fixed cap chart
make the cap independent of shell radius. This surface-with-boundary is
a disk. In a two-constraint corner chart the two constraint values are
coordinates. Translation along (1,1) increases both the minimum and its
smoothed version at unit speed. Their zero graphs differ by at most δ;
interpolating the translation to the identity outside the corner collar
is a homeomorphism carrying one material to the other. Thus the rounded
material is connected and its boundary double has genus zero. The cavity,
positive cylindrical passage, and infinite exterior remain connected;
rounding enlarges the fluid by these same attached corner collars.

For |s| small, ||DTs-I||<1/2 and the equation x=y-(Ts(x)-x) is a contraction.
This proves global invertibility of the ambient map, with a smooth inverse.
It moves both the inner wall and its junction coherently and is identity
near S_L. All legality statements therefore hold at each positive h.

The function φ in S.md has L² norm one, is positive in B_R, and solves
-Δφ=k²φ with zero boundary. Its value at zero is its smooth limit
k/sqrt(2πR). The identity
∫B_R(|∇u|²-k²|u|²)=∫B_R φ²|∇(u/φ)|²
for compactly supported smooth u establishes the lower spectral bound by
density. Equality has one-dimensional kernel: applying the identity to
interior cutoffs of a zero-energy minimizer, or equivalently testing its
weak equation against φ times cutoffs of u/φ, gives ∇(u/φ)=0 in every
interior compact set. Connectedness gives a multiple of φ. Compact
H¹_0→L² embedding gives a strict gap on the entire orthogonal complement.

At h=0 the ambient zero-material space is the direct sum of H¹_0(B_R)
and the exterior-of-B_L zero-trace space up to S_Rcut. It is contained in
V_h because the rounded material lies inside the closed shell. Every
H¹-bounded sequence in V_h has a weak limit zero throughout the shell:
compact sets away from the single axis are eventually material, and the
axis has measure zero. Ambient H¹ membership enforces the zero traces
on both limiting spheres. Moment-zero sequences have moment-zero limits.

The restriction of B_0 to W_0 is injective. The cavity block has had its
entire one-dimensional kernel removed; a restricted null vector also pairs
to zero with φ by its eigenfunction identity, so it is a full kernel
vector and vanishes. The exterior block vanishes by outgoing uniqueness.
Fredholm index zero gives an inverse. If the W_h inverse norms were
unbounded, take unit approximate null vectors, pass to the just-described
weak limit, and test against every fixed W_0 vector. The limit is zero.
Testing the approximate equation against the conjugated vector then
contradicts coercivity of Q, since its compact mass and boundary terms
converge to zero. This proves a uniform complementary inverse.
A fixed small complex s ball follows by a form-norm Neumann series.
Only the single complete ground-state direction was removed.

## 2. Exact Schur tuning and the same original load

At s=0, B_0(φ,t)=∫S_R q* t for t in V_h. The trace is supported in an
O(h²)-area cap including its rounded rim. The fixed-sphere trace estimate
H¹→H^(1/2)→L⁴ yields
|B_0(φ,t)|≤C h^(3/2)||t||_(H¹).
The full complementary inverse therefore gives
||w_0-φ||_(H¹)≤C h^(3/2).
Since ℓ(w_0)=1 and B_0(w_0,W_h)=0,
Z_h(0)=B_0(w_0,φ)=B_0(φ,w_0-φ)=O(h³).

Differentiating the fixed-space lift equation is legitimate on the
complex s ball. Both lift derivatives have zero moment, giving the exact
formula Z_h'(s)=B_s'(w_s,w_s). Second derivatives are uniformly bounded.
At zero, replacement of both lifts by φ costs O(h^(3/2)).
For the real radial velocity V_s(x)=Rχ(|x|)x/|x|, expand the derivative
of J_s and A_s. For two Helmholtz fields u,v its volume integrand is the
divergence of
V_s(∇u·∇v-k²uv)-(V_s·∇u)∇v-(V_s·∇v)∇u.
At a zero-Dirichlet cavity wall the flux is
-(V_s·n)∂n u∂n v. Hence
Z_h'(0)=-R q*² |S_R|+O(h^(3/2))=-2k²+O(h^(3/2)).
In particular the real derivative stays away from zero.

Write Re Z_h(s)=Re Z_h(0)+L_h s+R_h(s), with L_h→-2k²,
|R_h(s)|≤Cs² and |R_h'(s)|≤C|s|. For fixed ε, Aε is finite and
t_h² Aε=o(h³). The map
s↦L_h^(-1)(t_h²Aε-Re Z_h(0)-R_h(s))
is invariant and contracting on |s|≤Cε h³ for small h. It gives the exact
real root s_h=O(h³). The derivative remains nonzero on a small fixed
s interval, giving uniqueness there. No second eigenvalue constraint
has been imposed.

Let L_p(t)=〈(∂r-Λ_(S_Rcut))p,t〉 be the actual unit-plane load.
Let v_h in W_h solve B_s(v_h,t)=L_p(t) for all t in W_h.
The physical total field has exactly the decomposition
U_h=α_h w_s^phys+v_h^phys, Z_h α_h=L_p(w_s)=b_h.
Every test t in V_h decomposes as ℓ(t)w_s plus a vector in W_h, so
B_s(w_s,t)=Z_hℓ(t).
After the real change of variables this is the full volume source
-L_k w_s^phys=Z_h (φ/J_s)∘Ts^(-1), supported in Ts(B_R).
The lift is not a homogeneous exterior field throughout the cavity.

Outside all forcing and the material, the lift is outgoing. The
bilinear Wronskian of this lift and p on S_Rcut equals its FF4 far field
at -d, namely 4π f_h(-d), where f_h is its ordinary far field. Therefore
b_h=4π f_h(-d).
Testing the preceding moment identity against conjugate(w_s) uses
ℓ(conjugate(w_s))=1 and yields
Im Z_h=-k∫S²|f_h|².
This is the whole radiation Gram; the coefficient is k in ordinary
normalization, or k/(16π²) in FF4. Thus
Z_h=Re Z_h-ik G_h, G_h=||f_h||_2².
If Z_h vanished, the lift would be homogeneous outgoing on the full
connected fluid with zero wall and unit moment, contradicting uniqueness.

The filled-ball total field V, zero extended inside B_L, is a member of
W_0⊂W_h. Its complementary residual is the outer-cap functional
∫S_L g0 t, because Ts is identity there. Consequently
||v_h^phys-V||_(H¹(B_Rcut))≤C h^(3/2)
and its S_L trace has L¹ norm ≤Ch³. These are absolute estimates on
the complementary field, whose coefficient in U_h is one.

## 3. Relative transmission, all modes, and tuning stability

This section pays the estimate needed before multiplication by α_h.
Use dimensionless z=kx and fix Mcut>4. Cut the exact reference cylinder
at axial distances Mcut h from the two poles. The between-cut length is
l_h=1-2Mcut h. The receiver consists of the terminal stub, the entire rounded
outer junction, and the complete exterior up to S_Rcut. Ts is identity
on the receiver.

For every homogeneous outgoing receiver solution u with arbitrary
admissible disk trace and zero material trace, its sesquilinear form
obeys Re a_out(u,u)≥c||u||_(H¹(receiver))², for small h.
Here is the compactness proof. Reflect through the cut into a cylindrical
strip of length h and cut the extension off in the next strip.
The side Dirichlet condition gives
h^(-2)∫strip|u|²≤C∫strip|∇u|²,
so the extension has a uniform ambient H¹ and gradient bound. The
ambient gradient-plus-outer-trace inequality from §1 controls its norm.
If the receiver estimate failed, normalize a sequence to receiver H¹
norm one. Its extension has a weak limit supported outside B_L with
zero trace on S_L. Away from the limiting mouth point it solves the
homogeneous exterior equation with the full outgoing truncation.
A cutoff deleting a radius-r ball around the point has squared gradient
integral O(r); apply it first to smooth tests, then use density. Thus
the limiting weak equation holds through that point. Outgoing uniqueness
sets the limit to zero. The compact mass and DtN corrections vanish,
contradicting the positive reference energy. This proof estimates actual
receiving solutions, and includes all radiation modes.

For complex |s|≤c0h² the fixed-space lift is holomorphic and
||w_s-φ||_(H¹)≤C(h^(3/2)+|s|)≤Ch^(3/2).
Near an inlet cut, φ=0. Rescale space by h and values by h^(-1).
Transverse Poincare bounds the complete scaled H¹ norm. The pulled-back
coefficients differ from identity by O(h²), and their scaled fixed
derivatives are bounded. Interior and zero-side-wall elliptic estimates
on a smaller strip give an H² bound. Rescaling the trace product gives
|∫cut(A_s∇w_s·ν)conjugate(w_s)|≤C_(Mcut) h³.
No fundamental-mode assumption is made at the inlet.

Take β_h=μ/h-C_* with C_* fixed and sufficiently large. Multiply by the
real weight exp(β_h t) on the cylinder, starting at the inlet, and its
terminal constant exp(β_h l_h) on the entire receiver. Test the
homogeneous equation there with the weight squared times conjugate(w_s).
Every internal conormal term cancels. With u equal to weight times w_s,
the identity-coefficient tube integrand is
|∇u|²-(1+β_h²)|u|².
For complex coefficients the real-part error is at most
Ch²(|∇u|²+(1+β_h²)|u|²).
The first complete transverse Dirichlet eigenvalue gives
(1-Ch²)μ²/h²-(1+Ch²)(1+β_h²)≥c/h.
The remaining axial energy has a positive coefficient. The receiver
contributes at least c exp(2β_h l_h)||w_s||²_(H¹(receiver)).
The inlet flux bounds the right-hand side. Hence, uniformly on this
complex ball,
||w_s||_(H¹(receiver))≤C_(Mcut) h^(3/2)exp(-μ/h),
||Tr_(S_L)w_s||_(L¹)≤C_(Mcut) h³exp(-μ/h)=C_(Mcut) t_h.                 (3.1)
The L¹ bound follows by the receiver extension and the fixed-sphere L⁴
trace inequality. The finite exp(2Mcut μ+C_*) loss is included in C_(Mcut);
there is no exp(δ/h) loss. Every rounded outer piece is inside the
receiver, not discarded from this estimate.

We next identify the nonzero mass at s=0. The positive form D0+Λhalf
on the full energy trace space X is coercive. Its two harmonic extension
energies also show the functionals 1 and ψ_1 are continuous on X.
Their solutions f_in and f_out from S.md therefore exist uniquely.
For the entrance cell (lower half-space joined to the positive tube),
take unit background -t in the lower half-space. The derivative matching
equation for its trace is
-1+Λhalf f_in=-D0 f_in.
The correction is nonnegative: its negative part is an admissible energy
test and would have zero energy. The nonzero forcing and the harmonic
maximum principle make it positive on an interior disk. Thus A_in>0.
For the exit cell (upper half-space joined to the negative tube), prescribe
the growing tube component exp(-μt)ψ_1. The derivative matching equation
is D0 f_out-2μψ_1=-Λhalf f_out. Symmetry gives
∫Dunit f_out=2μ〈f_in,ψ_1〉=2μ A_in.                           (3.2)

The correction w_0-φ, extended through the material by zero and cut off
beyond the fixed outer sphere with a bounded extension, has squared
gradient norm O(h³). Blowing up the inner pole by h and dividing values
by h makes this a bounded D^(1,2)(R³) family with a uniform L⁶ bound.
The boundary spheres become planes, the relative rounding width is
O(h), and the mass coefficient in the scaled equation is h².
The volume source Z_h φ has vanishing scaled local size. The background
φ/h tends to (q*/k)min(t,0). Compact interior tests identify each weak
limit as the entrance problem with this linear part and a finite-energy
correction. The limiting cell is Lipschitz, and zero-extension membership
preserves its zero-wall energy condition; tests compactly inside it and
density suffice, without a uniform estimate at a shrinking rim.
A zero-wall finite-energy harmonic difference is zero by cutoff energy
testing. Thus every subsequence has the same entrance limit.
On a fixed positive tube slice, compact trace convergence and local
elliptic estimates identify the first decaying coefficient, measured
from the inner pole, divided by h as -(q*/k)A_in.

To transport this coefficient, use the complete disk expansion on the
exact cylinder at s=0. For every j,
κ_j=(λ_j/h²-1)^(1/2),
u_j(t)=A_(j,h)exp(-κ_j t)+C_(j,h)exp(κ_j(t-1)).
The endpoint equations are invertible; equivalently their DtN block is
κ_j[[coth(κ_j l_h),-csch(κ_j l_h)],
    [-csch(κ_j l_h),coth(κ_j l_h)]].
These blocks act on the whole energy-weighted trace sequence space.
The inlet bound and (3.1) bound both endpoint sequences. Solving the
two equations shows that the reflected term at the inlet carries a
round-trip exponential and is o(h). Thus the entrance calculation
indeed determines A_(1,h)/h, not merely the sum of incoming and reflected
fundamental coefficients.

For all j≥2 simultaneously, the off-diagonal block after removing the
natural energy weights and dividing by the first exponential is bounded
by C h^(-N)exp[-(sqrt(λ_2)-μ)(1-2Mcut h)/h] for some finite N.
This follows from csch(x)≤Cexp(-x) for x≥1; the remaining supremum of
polynomial κ_j factors times exp[-(κ_j-κ_2)l_h] is bounded for small h.
It is an operator estimate on the entire tail. Reflected exit modes
remain in the complete exit problem. Also κ_1=μ/h+O(h), so
exp(-κ_1)/exp(-μ/h)→1.

Divide the receiver field by h exp(-μ/h), blow up the outer pole by h,
and use (3.1). Its extensions have bounded Dirichlet energy on the
receiving half-space and each fixed tube segment. The far cutoff escapes
to infinity in scaled coordinates. The limiting equation is harmonic,
with zero wall, finite-energy half-space part, and growing tube
component -(q*/k)A_in exp(-μt)ψ_1. All other incoming modes have vanished
by the operator estimate. On a fixed negative slice the remaining
complete trace is in X; its decaying modal extension has finite energy
toward negative infinity. Subtraction of the specified growing term
therefore leaves precisely the finite-energy correction class.
Cutoff energy testing again makes the exit limit unique. It is
-(q*/k)A_in times the full exit-cell solution.

Bounded local H¹ extensions give compact L² trace convergence on each
fixed scaled disk. The actual sphere is a C¹-small graph there. The
part of the rounded cap outside the limiting disk has vanishing scaled
area and a bounded L⁴ trace, so it contributes vanishing L¹ mass.
Restoring physical area h²/k² gives, by (3.2),
t_h^(-1)∫S_L Tr w_0 dS→-(q*/k³)A_in∫f_out=m>0.              (3.3)

The S_L trace is a Banach-valued holomorphic map on |s|≤c0h², bounded in
L¹ by Ct_h. Cauchy's formula gives ||∂s Tr w_s||_1≤Ct_h/h² on the
half-sized ball. The same real root from §2 has |s_h|=O(h³), hence
||Tr w_(s_h)-Tr w_0||_1≤C h t_h.                            (3.4)
Both the mass limit and the total-variation bound survive at that exact
root. This relative bound is the essential interface; a polynomial
absolute error would fail after multiplying by α_h.


## 4. Complete physical coefficients and actual wall convergence

For the filled ball, the full Poisson kernel and its ordinary far field,
in a real orthonormal harmonic basis on the unit sphere, are
P_(Lξ)(rω)=L^(-2)Σ_(l,m) h_l^(1)(kr)/h_l^(1)(kL) Y_lm(ω)Y_lm(ξ),
P_(Lξ)^∞(θ)=(kL²)^(-1)Σ_(l,m) (-i)^(l+1)/h_l^(1)(kL)
                                       Y_lm(θ)Y_lm(ξ).
The first series is smooth with all fixed derivatives on separated
exterior collars; the second converges factorially with all derivatives.
There is no finite angular truncation. Exterior uniqueness gives the
exact Poisson representation for every actual S_L trace.

The trace of the lift is supported in a cap of diameter O(h/k).
Equations (3.1), (3.3), and (3.4), followed by this complete kernel, imply
t_h^(-1)w_h^phys→mP_y on separated collars,
t_h^(-1)f_h→mP_y^∞ in every fixed C^j(S²),
t_h^(-2)G_h→m²J.
A zero J would give zero far field for P_y and hence zero field by its
full outgoing expansion and continuation, contradicting its boundary
distribution δ_y. Thus J>0.

The reciprocity constant can be checked without another physical input.
For the outgoing Dirichlet Green function of B_L, its far field in x is
(4π)^(-1) times the total field in y for the plane exp(-ikθ·y).
Differentiation in the material normal at y gives
4πP_y^∞(-d)=g0(y)=B.
This is a kernel identity, not an extra measured illumination. It follows
also by the full exterior Green representation and its bilinear symmetry.
It is consistent with the FF4 Green/source convention in accepted
fact_id edce6d1507222d53, part 1.

At the exact tuning root the finite scalar equation becomes
(Aε-ik t_h^(-2)G_h)(t_hα_h)=t_h^(-1)b_h.
Its limit is nonzero in the denominator because J>0. Hence
t_hα_h→c=(Aε-ikm²J)^(-1)mB,
mc=B/(aε-ikJ)=zε.
The background, column, load, and Gram are therefore linked as
H=mP_y, b=mB, G=m²J. The incident coefficient stayed one.
In the scalar case the elementary inverse bound is
|(A-ikG)^(-1)|≤1/(kG); no multidimensional Frobenius inequality enters.

Let μ_h be the actual trace U_h|S_L times physical surface measure,
extended by zero off the aperture. It satisfies
sup_h ||μ_h||_TV<∞, μ_h(S_L)→zε,
because |α_h|=O(t_h^(-1)), the lift trace has L¹ size O(t_h),
and the complementary trace has L¹ size O(h³). Its support has diameter
O(h/k) about y. It need not converge in total variation to a Dirac mass.
The exact representation outside S_L is
U_h=V+∫S_L P_ζ dμ_h(ζ).                                    (4.1)

For a compact K⊂S_L\{y}, the true fluid conormal of P_ζ and any fixed
tangential derivative in x are smooth on K times a sufficiently small
cap about y. The same holds after one ζ derivative. Thus (4.1), including
its boundary limit, gives for every fixed j
||∂n U_h-(g0+zε K_y)||_(C^j(K))
 ≤C_(K,j)|μ_h(S_L)-zε|+C_(K,j)(h/k)||μ_h||_TV→0,             (4.2)
where K_y(x)=∂_(r_x)P_y(x) on S_L away from y. This proves the actual
boundary derivative convergence. Convergence on a separated exterior
collar alone has not been used to infer (4.2).

## 5. The local kernel, source regularity, and two scaled zeros

Here is the precise analytic input and its normal convention.
Ravil Gabdurakhmanov, On the Dirichlet-to-Neumann operator for the
Connection Laplacian, arXiv:2112.13466v1 (2021), Propositions 3.2, 3.4,
Corollary 3.5 and equations (3.6)–(3.10), constructs a classical
order-one tangential factor whose boundary symbol gives the DtN symbol.
In the paper's compact smooth Riemannian manifold with boundary and
smooth Euclidean vector bundle with compatible connection, a boundary
normal frame writes the negative connection Laplacian as
D_t²+iF D_t+Q(x,D_x), where t increases into the domain.
Proposition 3.2 constructs a classical tangential A of order one with
-L=(D_t+iF-iA)(D_t+iA) modulo a smoothing operator.
Its leading symbol is -sqrt(g^ij ξ_iξ_j). Proposition 3.4 identifies
the inward-coordinate derivative of the Dirichlet solution with
A at t=0 modulo smoothing; Corollary 3.5 identifies their complete
symbols. The recursion divides each next homogeneous equation by
2sqrt(g^ij ξ_iξ_j). These are the full local assertions used here.
The scalar trivial bundle gives our scalar factor, and the added
zero-order potential enters at order minus one. We use the factorization,
rather than the paper's compact-domain existence conclusion.

The paper calls ν outward in §2, but its equation (3.4) differentiates
the inward coordinate defined in §3.1. We therefore fix the sign directly:
in the half-space t>0 the decaying Fourier solution is exp(-t|ξ|), so
our derivative into the fluid has symbol -|ξ|. This explicit check
resolves the convention and does not import any compact-domain
solvability theorem into exterior scattering.

For additional detail of the adaptation, in fluid normal coordinates
L_k=∂t²+H(t)∂t+Δ_(Γ_t)+k².
Factoring into tangential first-order factors equates the principal
square to |ξ|²; the decaying root is negative. Successive homogeneous
symbol equations determine each next coefficient by division by 2|ξ|.
The potential k² occurs only in the degree-zero residual equation,
hence first changes the degree-minus-one coefficient. A boundary Poisson
parametrix localized in this collar has smoothing errors at the boundary
and compact smooth forcing away from it. The full outgoing inverse
from §1 corrects these errors smoothly up to the wall. Thus it has the
same local symbol for the actual exterior problem, regardless of an
interior eigenvalue or a cavity and positive channel. This also explains
why all lower symbol orders are retained.

The imaginary part of the full exterior DtN has a smooth real symmetric
kernel. Indeed bilinear Green symmetry makes the DtN transpose symmetric.
The outgoing flux form identifies its anti-Hermitian part with the Gram
of the complete Poisson far fields. Those far fields are smooth in the
source boundary point (they are conormals of the smooth actual
plane-wave response by reciprocity) and in the radiation direction.
Taking the two boundary normal derivatives in the Green identity gives
Im K_y(x)=k∫S² P_x^∞(θ)conjugate(P_y^∞(θ))dθ.                (5.1)
Transpose symmetry makes this kernel real symmetric. This identity is
smooth including x=y. The singular portion of the kernel is real.

For the same sphere at k=0 the complete exterior Poisson kernel is
P_y^Lap(rω)=(r²-L²)/(4πL|rω-y|³).
For example, it follows from the generating series of all Laplace
multipliers (L/r)^(l+1); its integral is L/r, as required for constant
boundary data. Differentiation on the sphere away from y gives
∂r P_y^Lap=1/(2π|x-y|³), with a positive sign.
The k and zero local symbols agree in orders one and zero, so their
difference has order minus one. On a local frequency shell |ξ|≈2^j,
a kernel derivative of order m has bound
C_N 2^(j(1+m))(1+2^j|x-y|)^(-N).
Sum shells below and above 2^j|x-y|=1, with N>1+m. For m=0,1 this yields
K_y(x)=1/(2π|x-y|³)+R_y(x),
|R_y(x)|≤C|x-y|^(-1), |∇_Γ R_y(x)|≤C|x-y|^(-2).             (5.2)
The same shell argument supplies any fixed higher off-diagonal
derivative used in (4.2), including derivatives in y. Smooth coordinate
and global errors add bounded kernels. The estimate is differentiated
at the operator level, not inferred by differentiating a bare asymptotic
of a sequence of eigenvalues.

Accepted fact_id 2c98210dc59fde04 part 1 says that the complete physical
current Im(conjugate(g0)dg0) is not flat at any boundary point. If it
were identically zero on S_L this would be impossible. At a point
where it is nonzero both B≠0 and a=d arg g0≠0. Continuity makes their
joint strict condition open, so a fixed dense enumeration can select
such a point. This fact is used only here, for the phase-regular port.

Put Xε(z)=exp_y(εz) in an orthonormal tangent frame. On a compact annulus
in the tangent plane,
zε/B=-2πε³+i4π²kJε⁶+O(ε⁹),
g0(Xε(z))/B=1+ε(dg0/B)_y(z)+O_(C¹)(ε²).
Chord and geodesic distance differ relatively by O_(C¹)(ε²).
The real remainder in (5.2) multiplied by ε³ is O_(C¹)(ε²).
The smooth imaginary kernel from (5.1) contributes O_(C¹)(ε³);
the imaginary coefficient multiplying the inverse-cube real kernel
has the same order. Consequently the anisotropically scaled real map
Fε(z)=(Re[(g0+zεK_y)(Xε(z))/B],
        ε^(-1)Im[(g0+zεK_y)(Xε(z))/B])
converges in C¹ on every such annulus to
F0(z)=(1-|z|^(-3),a(z)).                                   (5.3)
The second output row's remainder is O(ε), including the original
Taylor remainder and all kernel terms.

Choose e1=a^sharp/|a|. The two zeros of F0 are ±e2; its Jacobian rows
there are 3(±e2)^T and (|a|,0), with determinant ∓3|a|.
To keep quantitative slack explicit, choose two disjoint disks of
radius r0<1/8 around ±e2 on which
||I-J_±^(-1)DF0||<1/8, where J_±=DF0(±e2).
Choose ε so small that, on each of those closed disks,
sup ||J_±^(-1)(DFε-DF0)||_op<1/8 and
||J_±^(-1)Fε(±e2)||<r0/8. The maps
z↦z-J_±^(-1)Fε(z) have derivative norm <1/4 and send each disk
strictly into itself. Their unique fixed points give two transverse
zeros. Multiplication by B has real determinant |B|²; undoing the
imaginary-output scaling contributes ε and undoing the input scaling
contributes ε^(-2). Thus their physical Jacobians are
|B|² ε^(-1)(∓3|a|+o(1)).
The opposite signs are part of the conclusion, not a claim of a nonzero
total degree on the complete closed wall.

Now hold ε fixed. Let F_(h,ε) be the map in (5.3) with the limiting
conormal replaced by the actual ∂n U_h. Equation (4.2) gives its C¹
convergence to Fε on these same disks. Choose h so small that
sup ||J_±^(-1)(DF_(h,ε)-DFε)||_op<1/8 and
||J_±^(-1)(F_(h,ε)(±e2)-Fε(±e2))||<r0/8.
All these are induced Euclidean operator or vector norms. The actual maps
have derivative contraction norm <3/8 and center displacement <r0/4,
so still send the radius-r0 disks strictly inside themselves.
They have genuine transverse zeros of the finite-h physical conormal.
This explicit choice avoids demanding an improved center error from
h when an earlier ε error was already fixed.

Decrease h until the complete mouth and rounding cap radius is <ε/8.
The zero disks lie near distance ε from y and have radius <ε/8.
A smaller open patch about either zero is therefore separated from
the mouth by >ε/4. Its radial inward collar can be chosen of width
min(ε/32,1/(8k)), reduced if necessary, and is disjoint from the
inner tuning support. Every margin here is positive before selecting
any descent direction. No simultaneous ε,h limit is required.

## 6. Exact variations and the moving adjoint source

Fix one finite-h body, or more generally any fixed legal D and Σ in S.A.
The complete truncated outgoing weak problem on the fixed fluid domain
has an inverse by §1. Pulling a fixed smooth graph curve back to this
domain gives C² coefficient and boundary-load families. A norm-small
inverse perturbation proves C² dependence in H¹; local boundary elliptic
estimates in fixed smooth charts give all traces needed below.
The same argument with lifted Dirichlet data gives continuity of the
full outgoing DtN H^(1/2)→H^(-1/2) under a fixed smooth graph family.
All constants may depend on this fixed positive-h geometry.

The adjoint is S_Σ conjugate(T) minus its full outgoing Γ-Dirichlet
correction. It satisfies L_k v=-conjugate(T)δΣ and the jumps in S.md.
For an outgoing homogeneous w with trace f on Γ, split the bilinear
Green identity at Σ. The fluid-outward inner normal is -n and the
outgoing/outgoing infinity Wronskian vanishes, giving
∫Σ conjugate(T)w=∫Γ f q.                                   (6.1)

Take graph curves f(t)=tρ+t²α/2 and σ(t)=tη+t²β/2, with real smooth
ρ,α supported in P and η,β on the whole Σ. Let w be the Eulerian first
physical field derivative and a2 the second. Since the original plane
is fixed, w and a2 are outgoing. Twice differentiating the actual
zero trace at the material wall gives
w|Γ=-ρg,
a2|Γ=2ρΛΓ(ρg)+HΓρ²g-αg, HΓ=div_Γ n.                        (6.2)
Here ∂n²U=-HΓg follows from the Helmholtz equation and zero tangential
trace. Let W=w|Σ. The observation trace derivatives are
dot T=W+ηr,
ddot T=a2|Σ+2η∂N w+η²∂N²U+βr.                              (6.3)
Thus the complete reference-area first variation is
K'=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).                      (6.4)

Before stationarity the second derivative includes the curvature and
acceleration pairings from (6.2)–(6.3). At joint stationarity these
pairings vanish, and only then the full joint Hessian becomes
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η²,
Q(ρ)=||W||²_(L²(Σ))+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U).                               (6.5)
No response norm, mixed term, radiating mode, or part of the induced
complete source is omitted.

The distributional source derivative provides a separate check of
the reference-area convention. At the moving Σ its physical density
is conjugate(T_t)/J_t, with J_t the surface Jacobian. Testing its
pushforward against φ gives
∫Σ conjugate(T_t(x))φ(x+σ(t,x)N(x))dS_x.
Differentiation yields
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),
dot v|Γ=-ρq.                                               (6.6)
The jumps are [dot v]=ηconjugate(T) and
[∂N dot v]=-conjugate(W)-ηconjugate(r).
Indeed for a piecewise homogeneous u,
L_k u=div([u]NδΣ)+[∂N u]δΣ at the interface.
If jumps are instead differentiated geometrically, the HΣηconjugate(T)
term from the reciprocal area factor cancels the shifted second normal
derivative term. No extra curvature source survives in this objective.

All original-wall sources are retained as well: for extension by zero
inside D, L_k(1_G w)=(∂n w)δΓ+div((w|Γ)nδΓ).
Having zero Dirichlet trace outside P does not erase its induced
conormal on the rest of Γ.


## 7. The real Hessian symbol and division through the actual zero

Assume the two stationarity equations from (6.4). At a transverse zero use
the actual coordinates (x,y)=(Re g,Im g), and write q=A+iC with A,C real.
The stationary equation is xA-yC=0. On x=0, continuity gives C(0,y)=0
including y=0. Hence
C(x,y)=x b(x,y), b(x,y)=∫_0^1 ∂x C(tx,y)dt.
Substituting gives A=yb first for x≠0 and then everywhere. Therefore
q=i b conjugate(g) with one real smooth b through the zero.
In particular q itself vanishes at that zero. This is smooth division
by a coordinate via the fundamental theorem of calculus, not division
by the complex conormal.

Let ΛΓ=Rop+iIop denote real and imaginary kernels. Green reciprocity
makes them real bilinearly symmetric. Section 5 gives principal symbol
-|ξ| for Rop, with the entire Iop smoothing. Write g=u+iv0.
Expanding the material quadratic term in (6.5), and symmetrizing for
real controls, gives the exact real symmetric operator
Aop=M_(v0)[M_b,Rop]M_u-M_u[M_b,Rop]M_(v0)
 -M_(bu)Iop M_u-M_u Iop M_(bu)
 -M_(bv0)Iop M_(v0)-M_(v0)Iop M_(bv0).                     (7.1)
The first line equals
M_(v0)[[M_b,Rop],M_u]-M_u[[M_b,Rop],M_(v0)].
The would-be order-zero contributions therefore cancel as an exact
operator identity, not just at one cotangent point.

With the convention D=-i∂, the double commutator [[M_b,Rop],M_u]
has principal symbol ∂ξ²(-|ξ|)(db,du).
On a nonzero-g patch, u dv0-v0 du=|g|²dθ for θ=arg g, where dθ
is the single-valued one-form Im(dg/g). Since
∂ξ²(-|ξ|)=-(Id-ξhat⊗ξhat)/|ξ|,
the resulting degree-minus-one symbol is
a_(-1)(x,ξ)=|g|²/|ξ| [db·dθ-(db·ξhat)(dθ·ξhat)]
           =|g|²/|ξ| db(τ)dθ(τ),                          (7.2)
with τ a unit tangent perpendicular to ξ. Coordinate measure and the
lower-order symbol of Rop contribute only lower orders after the two
commutators. The map ρ↦W is smoothing because Γ and Σ have positive
separation, so its positive squared norm also contributes no symbol.

If (7.2) is negative somewhere, choose a bump A0 and a real local phase
ψ with dψ≠0 so it remains negative on the bump support. The real test
ρ_N=A0 cos(Nψ) gives
Q(ρ_N)=(2N)^(-1)∫A0² a_(-1)(x,dψ)dS+O(N^(-2)).             (7.3)
To see the sign and factor, apply the local symbol integral separately
to exp(±iNψ). The diagonal products give one half of the degree-minus-one
symbol; the same-sign oscillatory products have nonstationary phase.
Every smoothing contribution, including ||W||², decreases faster than
any fixed inverse power. The lower symbol terms yield O(N^(-2)).
This works with a finite sufficiently large N, which is then fixed.

If no such negative symbol point exists, (7.2) is nonnegative for every
tangent direction on the punctured g-coordinate disk. For a nonzero
real covector β, the condition α(t)β(t)≥0 for every t implies
α=λβ, λ≥0. Indeed a nonzero restriction of α to ker β, added with either
sign to a vector where β=1, would contradict the condition; the
remaining scalar coefficient is nonnegative. Here dθ is nonzero
throughout the punctured disk because g is a coordinate map. Thus
db=λ dθ with smooth λ≥0 there.

For each sufficiently small s>0 use the actual closed curve
γ_s(t)=g^(-1)(s exp(it)), 0≤t≤2π.
It has dθ(dot γ_s)=1, independently of the sign of the physical
Jacobian of g. Periodicity of the single-valued smooth b gives
0=∫_0^(2π) λ(γ_s(t))dt.
Every integrand is continuous and nonnegative, so λ=0 on each circle.
Their union fills the punctured disk. Therefore b is constant there,
and smoothness extends the same constant c across its center.

This argument proves the necessary symbol implication for the full
Hessian before using its material restriction. It does not claim
symbol nonnegativity suffices for the Hessian to be nonnegative.
Conversely, excluding the constant case below forces a negative symbol
point and hence an actual negative material-only direction by (7.3).

## 8. Connected fluid, the entire observation jump, and the contradiction

The whole Ω=E\closure(D) is connected. A point in Ω has a path to infinity
in the connected own fluid of D. Stop it at the first crossing of Σ;
the part before crossing lies in Ω and reaches its interior collar.
The collar of the complete connected Σ is connected and disjoint from
D, because the separation is positive. Every component of Ω meets that
same collar. This includes the cavity and the full positive passage.

If q=i c conjugate(g) on the open zero patch, set z=v-i c conjugate(U)
in Ω. It has zero Dirichlet and conormal data there on Γ. Zero extension
through a smaller smooth patch produces a distributionally homogeneous
Helmholtz solution, since both interface distributions vanish. Interior
elliptic analyticity and connected continuation yield z=0 on all Ω.
For example analyticity follows locally by lifting a Helmholtz solution
u(x) to the harmonic function exp(kt)u(x) in one extra variable.

Continuation stops at Σ. Its exterior outgoing trace is
v|Σ=i c conjugate(T), while its inner derivative is
i c conjugate(r). The full source jump therefore gives
i c(ΛΣ conjugate(T)-conjugate(r))=-conjugate(T).             (8.1)
Green's identity for U on the whole Ω gives
Im∫Σ conjugate(T)r=0; the whole-Σ stationarity equation gives the
real part zero. Multiplication of (8.1) by T and full-wall integration
gives
i c AΣ=-M, AΣ=∫Σ TΛΣ conjugate(T).                          (8.2)
If c=0 then (8.1) would give M=0. Otherwise AΣ=iM/c, so Re AΣ=0.
This contradicts the independent EΣ(T)≠0.

As a normalization check, the homogeneous outgoing field with trace
conjugate(T) on Σ has nonzero far field when T≠0, by uniqueness.
The full FF4 flux identity of accepted edce6d1507222d53 part 1 gives
Im AΣ=k||F_(EΣ conjugate(T))||²/(16π²)>0,
and (8.2) also implies c>0. This sign is compatible but is not needed
for the real-energy contradiction. Neither a source term nor a
bounded hidden-fluid component was removed.

It follows that joint stationarity under the hypotheses of S.A forces
a negative symbol point in (7.2); otherwise the preceding phase circles
and jump give a contradiction. A finite-frequency real material
direction from (7.3) has Q<0 in the entire Hessian (6.5).

## 9. A finite legal step and the non-spherical energy margin

If FΓ=Re(gq) is not identically zero on P, choose a nonnegative bump χ0
meeting its nonzero set and set ρ=χ0FΓ, η=0. Then
K'=-∫χ0FΓ²<0.
If FΓ=0 but FΣ=Re(conjugate(T)r) is not identically zero, set ρ=0 and
η=-FΣ on the complete observation wall, giving K'=-∫ΣFΣ²<0.
If both vanish, §8 supplies a fixed smooth material-only direction
with K'=0, K''=Q<0.

Extend the selected controls using fixed normal collars to compactly
supported ambient smooth vector fields Vρ,Vη. They can be chosen with
finite C¹ bounds controlled by the corresponding fixed C¹ graph norms.
For the constructed material the support near P avoids the cavity,
channel, mouth and inner tuning. Choose t>0 after these fields, the
body, the zero, and any oscillation integer N have been fixed. Impose
t(||DVρ||∞+||DVη||∞)<1/4,
t(||ρ||∞+||η||∞)<dist(closure(D),Σ)/4,
and displacements smaller than half both collar widths.
The ambient maps are global diffeomorphisms and preserve the complete
material, boundary and fluid topology, positive channel, and strict
nesting. Their support leaves the old inner geometric tuning unchanged.

The actual fixed-geometry Taylor expansion from §6 now gives a decrease:
in a first-order case make its remainder smaller than -tK'/2; in the
stationary case make it smaller than -t²Q/4. Further decrease t until
the change in K is less than K(0,0)/2. Then
0<K(tρ,tη)<K(0,0).
This is a finite step for the full objective. The changed Schur scalar,
original-plane load and radiation Gram are the ones of the changed
physical domain; no effective coefficient is frozen during variation.

The observation energy condition is separately paid as follows.
For real z>0 set P_l(z)=|z h_l^(1)(z)|². Multiplying the finite
outgoing formula by its conjugate makes this a polynomial in z^(-2):
P_l(z)=Σ_(j=0)^l a_(l,j)z^(-2j), a_(l,0)=1.
Odd powers cancel in conjugate pairs. The radial ODE gives
P_l'''+4(1-l(l+1)/z²)P_l'+4l(l+1)z^(-3)P_l=0.
Matching coefficients gives
a_(l,j+1)=[(2j+1)(l(l+1)-j(j+1))/(2(j+1))]a_(l,j)>0
for 0≤j<l. Thus for every l,
Re[k(h_l^(1))'(kℛ)/h_l^(1)(kℛ)]
=-1/ℛ-(1/ℛ) [Σ j a_(l,j)(kℛ)^(-2j)]/
                       [Σ a_(l,j)(kℛ)^(-2j)] ≤-1/ℛ.
Finite harmonic sums and density in H^(1/2) give the full quadratic
inequality
Re∫S_ℛ conjugate(f)Λ f≤-||f||²/ℛ.                         (9.1)
The real multipliers have absolute value at most (l+1)/ℛ, so the
quadratic pairing converges on this trace space. This proof sums every
angular mode.

The outgoing decay of the fixed finite-h s_D permits ℛ with |s_D|≤1/2.
Since |p|=1, M0>0 and (9.1) applied to f=conjugate(T0) yields
E_(S_ℛ)(T0)≤-M0/ℛ.
For the quadrupole graph Σδ, the actual U_D is smooth in a neighborhood
of all surfaces for sufficiently small δ. Its pulled-back trace and
the surface Jacobian are continuous. The full outgoing map on these
surfaces is continuous H^(1/2)→H^(-1/2) by the pullback inverse and
normal-trace argument in §6. Consequently
|E_(Σδ)(Tδ)-E_(S_ℛ)(T0)|<M0/(2ℛ)
for |δ| sufficiently small. Reduce |δ| further to preserve strict
enclosure and positive radial graphs. The radial function is even and
nonconstant for δ≠0. A sphere with this central symmetry would have
center zero and constant radius, so these surfaces are non-spherical.
This proves S.C. No arbitrary-surface negativity is inferred.

## 10. Endpoint audit and exact local diagnostic

The theorem's quantifiers are ordered: choose k,d and a phase-regular
port; choose ε and its finite Aε; choose h>0 and the exact real root;
fix the actual zero patch and observation wall; fix a smooth descent
direction and, if needed, a finite N; only then choose t. All source
coefficients at the first limit come from the same root.

Even strict decrease at every nonzero iterate supplies neither a
quantitative decrease rate nor a geometric compactness theorem. Positive
decreases can have a finite sum with a positive limiting residual.
Directions, inverse norms and Taylor constants may deteriorate. If the
reference area is reset at successive walls, even the objectives being
compared require a uniformly controlled identification of their measures.

A repeated descent argument would have to pay at least the following
interfaces in its chosen topology:
* positive separation and strict differentness, nonzero channel width,
  embedded collars and reach, bounded support, complete material and own
  fluid connectivity, and control of accumulated graph derivatives;
* a transverse zero with quantitative inverse-Jacobian and C¹-conormal
  control on a patch that stays away from mouth and tuning regions;
* actual complete source/load/Gram estimates and forward/adjoint inverse
  bounds for the changed bodies, rather than retained effective coefficients;
* a suitably normalized nonvanishing observation-energy condition,
  trace regularity, fixed-area comparisons and Taylor remainders;
* enough cumulative decrease and enough compactness to pass the physical
  fields and whole-wall traces to a legal limiting scattering problem.
The present proof pays these only locally at one fixed body and one
step. In a regular limit with T→0 in H^(1/2), the unnormalized energy
also tends to zero, so a fixed absolute negative energy margin is not
the appropriate possible root budget. No iteration theorem is asserted.

There is a stronger exact endpoint restriction in the specified family.
Use accepted fact_id c9b870abbc056ca4 at the fixed sphere S_ℛ and the
same k,d. Let its complex width and norm threshold be σ*,η*.
For ω=u+iv on ω·ω=1 with |v|≤σ*, |ω|²=1+2|v|².
Therefore the entire polynomial graph
Fδ(ω)=δ[(d·ω)²-1/3]
satisfies sup|Fδ|≤|δ|(4/3+2σ*²).
Taking δ in the non-spherical energy family smaller if necessary gives
a strict accepted strong-analytic margin.

If a legal D compactly contained in this Eδ had U_D=0 on all Σδ,
the restriction of U_D outside Eδ would solve exactly Eδ's sound-soft
problem for p. Outgoing uniqueness gives U_D=U_(Eδ) there and equality
of their full complex FF4 data. The accepted singleton fiber theorem
forces D=Eδ, contradicting strict nesting. It imposes no sphere-like
assumption on D, so the cavity of the source construction does not
evade this endpoint restriction.

The same argument applies to convergent sequences with legal limit
bodies, strict limiting separation, convergent actual wall traces,
residual tending to zero, and observation limit inside that accepted
strong analytic neighborhood. At least one of these premises must fail.
An arbitrary smooth η can leave the strong analytic class, even when
small in finitely many smooth norms. The statement does not rule on an
endpoint outside the accepted class. The finite step intentionally
keeps its residual positive and is consistent with all these facts.

Finally, g=(x²+y²)exp(ix), b=x and q=i b conjugate(g) give the claimed
local diagnostic. The only zero of g is the origin, dg(0)=0,
Re(gq)=0, db=d arg g=dx off the zero, and
Im(conjugate(g)dg)=(x²+y²)²dx has a nonzero finite jet.
Nevertheless b is nonconstant, and the phase winds zero times around
any small circle. This verifies only the failure of a local
smooth-function implication from nonflatness; it is neither a physical
Helmholtz realization nor an obstacle counterexample.

The reconstructed proof therefore preserves both the physical
source-zero theorem and its finite full-objective consumer, with the
explicit one-step scope in S.md. No original CB pair, root, convergent
iteration, or general uniqueness conclusion has been established.

# END P.md

# BEGIN SOURCE_SCOPE.md
# Complete gate source and scope ledger

Execution backend PHAROS. Worker stage11n, 2026-10-22.
This packet implements TASK.md's single authorized C2 gate. No unaccepted
source is a predecessor, and no general multiplet theorem is used.

## Authorization and release

TASK.md was read first and frozen; its hash still agrees with the live task.
Native records 6c34d24028f2f282 and 7342dcd06cee40dc were fetched in full.
The entire mandatory report worker_report/stage11r2b/20261022T014508Z.md
was read. They confirm the preceding gate accepted fact 5548e170a60211ff,
native verification 4a88919c67d02d8c, then exited and released the slot.
That fact is release evidence only, not a mathematical predecessor here.
A preflight process query found no matching verifier process.
Exactly one fact_submit is authorized. No automatic retry or successor
work follows the verdict, including a service error or write failure.

## Native source binding and preservation

The complete a31 native finding 4351823c0cc44772 was fetched directly.
Its evidence is exactly 70750 characters, status unverified, fact_id null,
and equals the copied original_a31/NATIVE_GM_EVIDENCE.md byte text,
including final-newline behavior. Its original statement SHA256 is
669b36b31b6ea6f507171bafcbda8460d7e9849fb793ac1c5ab441a63aede2db;
proof SHA256 is
52180098cce130b512a70ecad98e9ad57fb15dcb89709ad3d193b437fb22689a.

The complete b18 native finding f15e4046bead5f9a was also fetched directly.
Its 244022-character evidence, status unverified and fact_id null,
equals original_b18/NATIVE_GM_EVIDENCE.md exactly. Original statement
SHA256 is 54ea52013f13856e45560395f70fc51bdbdb946aff4d10503bf25cec88a398f2;
proof SHA256 is
93fd897b7e6d2af0d8f7a590ee8ad0c83981df48d2c2f6c3b83b385d0cb05170.
Both entire public source directories were copied unchanged, including
their complete original embedded scalar-source evidence, reports,
bindings and author status. Source files are never edited in place.

## Personal carrying reads

All of a31 S (158 original lines), P (819 original lines), CHANGE_MAP,
SOURCE_SCOPE and RESULT were read. All of b18 S (243 original lines)
and P (892 original lines) were read. The source audit is independent
of either author's correctness judgment.

The actual scalar carrying source sections personally read were:
N29_COMPLETE_SOURCE_EVIDENCE.md 457–778, 1513–1821, 1857–2007 and
2098–2432, including the full 10A receiving/coercivity/weighted/all-mode/
relative-parameter proof and its finite consumer. The tail 2280–2432
was reread separately after a combined display was truncated.
ROUND17_COMPLETE_EVIDENCE.md 347–765 was read for the entire source,
reference-area, full-Hessian, constant-lock and full-sphere interfaces.
Unused general-degree classifications and the full historical library
are not claimed as new personal reads or used as accepted bridges.

The complete native accepted statements of 2c98210dc59fde04,
edce6d1507222d53 and c9b870abbc056ca4 were fetched and read.
Only part 1 of the first two is invoked: phase-regular port selection
and complete outgoing/source/FF4 conventions. c9 is used solely for
its exact strong-analytic singleton-fiber endpoint boundary.
These three are the complete declared predecessors. Their predecessor
DAGs are not reconstructed here. Native fact_search preceded preparation;
its adjacent hits supply no duplicate of this complete physical object.

The complete task-named N29 rejection was read. Its wrong verdict and
one critical norm error plus two specification gaps are respected in
full. The n32 repair 8ff0b1033bc06564 is not used or promoted, and no
unchallenged portion of an earlier rejection is treated as accepted.

## Changes from the independent source

The full mathematical proof in a31 Sections 1–10 is retained internally.
The statement now explicitly defines the ambient Sobolev spaces, surface
spectral norms, complex bilinear dual pairings, scalar and induced
operator norms, zero-material and moment spaces, full disk trace energy
space, half-space forms, total variation, graph derivatives and full
joint Hessian/source jumps. The combined physical conclusion appears
last. This does not weaken a physical premise to an arbitrary source.

In the proof, Mcut replaces the cut-distance M, and beta_h (written β_h)
replaces the exponential weight's b_h, leaving b_h as the original-plane
load. The two contraction perturbations are explicitly measured after
multiplication by J_±^(-1); epsilon errors are paid before h errors,
with the original strict 1/8 and r0/8 slack. The decaying-fluid normal
sign is unchanged. The primary local theorem's context and exact
factorization assertions are expanded. No new aperture, global DtN
sign, analytic-wall continuation or multiplet claim is added.

The scalar inverse is an absolute-value inequality. Every disk mode,
receiver interaction, actual volume forcing, original unit-plane load,
full Gram, exact real root and relative trace estimate at that same
root remains in P. Actual material-conormal convergence is the stated
C^j(K) convergence away from the mouth, proved by bounded total
variation and exact mass convergence of the physical aperture trace.

## Exact primary literature

Ravil Gabdurakhmanov, On the Dirichlet-to-Neumann operator for the
Connection Laplacian, arXiv:2112.13466v1 (2021),
https://arxiv.org/abs/2112.13466v1 .
The current official arXiv record lists only v1. A targeted filename
check of shared literature and this worker's downloads found no exact
saved copy. The exact PDF was downloaded into downloads/c2-gate-20261022
and extracted once. The personally read text ranges are 118–174 and
427–873: definitions and normal words, boundary coordinates, full
Proposition 3.2 recursion, Proposition 3.4 smoothing proof and
Corollary 3.5. Missing text from a truncated combined display was
reread separately. No whole-paper reading is claimed.
PDF SHA256: 040dbbed665e143967f677c26b22ab29c28c58bfb1f3ccee4575e14f4018451a.
Text SHA256: 91eecbed9a9adcb80dd257722c6eb14f58fc74065c5b31536e4470a5892c1332.

The exact Matlas kernel query returned Corollary 3.5 with this title
and arXiv identifier; adjacent results from the first two searches
were not used. EXTERNAL_REFS.json retains the precise structured input.
The paper's word “outward” is not silently equated to its inward
coordinate formula: exp(-t|ξ|) fixes our material-to-fluid derivative
sign. Scalar/trivial-connection, zero-order-potential and full
outgoing-inverse adaptations are proved in P Section 5. The paper
provides no claimed aperture asymptotics or global observation sign.
The do-not-cite/superseded guidance section was read at its exact path.

## Exact scope and historical credit

The candidate proves actual positive-h original-plane source zeros and
one finite complete-residual descent under the independently justified
energy hypothesis, including the explicit non-spherical family.
It does not prove an enclosing zero wall or an original counterpair.
The selected quadrupole observer can lie inside accepted c9's strong
analytic family; there a distinct strictly nested exact root is
excluded. General smooth observation motions can leave that family.
No conclusion about endpoints outside the accepted range is inferred.

The unpaid iteration margins remain explicit: cumulative decrease,
inverse and source/load/Gram budgets, quantitative transverse-zero
persistence, geometry/collars/channel/separation, reference-area
comparisons, energy normalization and Taylor control. All historical
C093–C095/R019, C127 and C128 scopes and credit remain unchanged.
No historical source is silently made a new accepted predecessor.

There has been no private-memory access (including this worker's),
mathematical computation, sub-agent, Goal/model/account change,
other-project/C158 access, external message/publication, or direct
fact/GM backing-store edit. Metadata comparison, hashing and public
mathematical retrieval are auxiliary operations, not mathematical
computation. The native GM and fact APIs and the mandatory round report
are the permitted project-level writes.

# END SOURCE_SCOPE.md

# BEGIN SELF_AUDIT.md
# Pre-submission whole-object audit

Status: author audit only, not mathematical acceptance.
The exact original a31 S/P and all carrying scalar interfaces were read.
The whole proposed physical construction remains in the submitted proof;
neither the Hessian consumer nor the local zero map is substituted for it.

Scalar construction: the full ground-state complement, uniform inverse,
cap residual, real tuning derivative -2k², same-root exact unit-plane
loading, whole radiation Gram, receiver coercivity, full disk modes,
complex-parameter relative transfer and actual wall conormal limit are
all retained. The scalar inverse uses absolute value.

Consumer: fixed reference area, full joint Hessian, actual Sigma source,
both differentiated jumps, full material source, smooth division through
the rank-two zero, phase circles, connected-fluid continuation stopped at
Sigma, complete jump and independent real-energy contradiction are
retained. A finite frequency is fixed before its small graph parameter.

Geometry and endpoint: all legal-CB conditions and finite positive h
are paid; the explicit non-spherical family has its own energy proof.
The observer can be in the accepted strong-analytic singleton family.
No distinct separated exact root exists there. Outside that accepted
scope this finite decrease neither proves nor rules out an endpoint.
Every iteration/source/inverse/geometry/Taylor margin remains unpaid.

Precision: the statement's surface Sobolev formula is explicitly a
SQUARED norm; all dual and trace spaces are specified. The two small
contraction perturbations are measured with the fixed inverse Jacobian
in the induced operator norm, with epsilon before h. Exponential
weight beta_h and original-plane load b_h are distinct variables.

The full request will be submitted once after publication and freezing.
Any native error/rejection/write failure is terminal for this assignment.

# END SELF_AUDIT.md
