# stage11a independent C2 reconstruction

AUTHOR_UNVERIFIED. No fact_submit or gate. Complete independent statement, carrying proof, precision-repair map, outcome, and source/read ledger follow. The task-named unaccepted source packets are identified by their exact native binding and remain source evidence, not accepted predecessors.

# BEGIN S.md

# Independent reconstruction: physical conormal zeros and one residual descent

Worker stage11a, continuation round, 2026-10-22. Execution backend PHAROS.
AUTHOR_UNVERIFIED. This is an independent reconstruction of stage11b round18,
native finding f15e4046bead5f9a, not a verifier verdict. No fact_submit is
authorized or made. The reconstructed conclusion has the author's one-step
scope. The endpoint restriction below is made more explicit.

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

Here is the complete finite-h material. In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Let mδ be the minimum of three real coordinates convolved with the
product of three fixed even smooth probability densities supported in
(-δ,δ), and put Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with
Rcut>L, let V_h be the ambient H¹
functions zero in k^(-1)Dhat_h, ℓ(u)=∫B_R φu, and W_h=V_h∩ker ℓ.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s in φ+W_h satisfy B_s(w_s,t)=0 for all t in W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). On the trace energy space
X=H^(1/2)_(00)(Dunit), let D0=sqrt(-Δ_Dunit) in the full eigenbasis and
Λhalf be the positive half-space DtN of the zero-extended disk trace.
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
Σδ={(ℛ+δ[(d·ω)²-1/3])ω:ω∈S²}
enclose D strictly, are legal non-spherical walls, and satisfy
E_(Σδ)(U_D|Σδ)<-M0/(2ℛ).
Thus A applies to this complete family. A remains valid for any other
legal enclosing Σ under its explicitly retained energy hypothesis.

## D. Endpoint scope, including accepted reference uniqueness

A gives one finite decrease with positive residual. It gives no lower
bound on the amount of decrease, no uniform inverse or Taylor remainder,
no summable geometric cost, and no convergent root construction.

Accepted fact_id c9b870abbc056ca4 states that for each fixed k,d,ℛ,c there
are σ*>0 and η*>0 such that every real radial graph F, holomorphic near
the closed complex sphere strip
Q_(σ*)={ω∈C³:ω·ω=1, |Im ω|<σ*},
with sup|F|<η*, has singleton full same-p CB fiber among all legal
competitors. This is a strong analytic norm, not the C∞ shape topology.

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

The local diagnostic g=(x²+y²)exp(ix), b=x, q=i b conjugate(g) has
Re(gq)=0 and db=d arg g away from its zero, but nonconstant b and zero
winding index. It is a smooth-function diagnostic only, with no claimed
Helmholtz or original-plane realization. It explains why nonflatness
cannot replace the real-rank-two source hypothesis.

# END S.md

# BEGIN P.md

# Complete independent carrying proof

stage11a, 2026-10-22. AUTHOR_UNVERIFIED. The statement is S.md.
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
Use dimensionless z=kx and fix M>4. Cut the exact reference cylinder
at axial distances Mh from the two poles. The between-cut length is
l_h=1-2Mh. The receiver consists of the terminal stub, the entire rounded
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
|∫cut(A_s∇w_s·ν)conjugate(w_s)|≤C_M h³.
No fundamental-mode assumption is made at the inlet.

Take b_h=μ/h-C_* with C_* fixed and sufficiently large. Multiply by the
real weight exp(b_h t) on the cylinder, starting at the inlet, and its
terminal constant exp(b_h l_h) on the entire receiver. Test the
homogeneous equation there with the weight squared times conjugate(w_s).
Every internal conormal term cancels. With u equal to weight times w_s,
the identity-coefficient tube integrand is
|∇u|²-(1+b_h²)|u|².
For complex coefficients the real-part error is at most
Ch²(|∇u|²+(1+b_h²)|u|²).
The first complete transverse Dirichlet eigenvalue gives
(1-Ch²)μ²/h²-(1+Ch²)(1+b_h²)≥c/h.
The remaining axial energy has a positive coefficient. The receiver
contributes at least c exp(2b_h l_h)||w_s||²_(H¹(receiver)).
The inlet flux bounds the right-hand side. Hence, uniformly on this
complex ball,
||w_s||_(H¹(receiver))≤C_M h^(3/2)exp(-μ/h),
||Tr_(S_L)w_s||_(L¹)≤C_M h³exp(-μ/h)=C_M t_h.                 (3.1)
The L¹ bound follows by the receiver extension and the fixed-sphere L⁴
trace inequality. The finite exp(2Mμ+C_*) loss is included in C_M;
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
by C h^(-N)exp[-(sqrt(λ_2)-μ)(1-2Mh)/h] for some finite N.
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
The coordinate in §3 is positive into the domain and the selected
factor has leading symbol -sqrt(g^ij ξ_iξ_j). A zero-order potential
enters at order minus one. We use this local factorization only.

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
Choose ε so small that the derivative error is <1/8 and the center
error ||J_±^(-1)Fε(±e2)||<r0/8. The maps
z↦z-J_±^(-1)Fε(z) have derivative norm <1/4 and send each disk
strictly into itself. Their unique fixed points give two transverse
zeros. Multiplication by B has real determinant |B|²; undoing the
imaginary-output scaling contributes ε and undoing the input scaling
contributes ε^(-2). Thus their physical Jacobians are
|B|² ε^(-1)(∓3|a|+o(1)).
The opposite signs are part of the conclusion, not a claim of a nonzero
total degree on the complete closed wall.

Now hold ε fixed. Equation (4.2) gives C¹ convergence of the actual
scaled maps on these same disks. Take h so small that the additional
derivative error is <1/8 and center error <r0/8. The actual maps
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

# BEGIN CHANGE_MAP.md

# Exact change and scope map

This is an independent author reconstruction, not acceptance. Original
B18 bytes remain in sources/. New S/P are self-contained at the claimed
one-step scope.

| Interface in B18 | Independent location | Outcome |
|---|---|---|
| S §3 / P §4 scalar physical realization | S.B / P §§1–4 | Same R=π/k, L=(π+1)/k, one port, original p, positive h, real negative target and exact same Schur root. Entire scalar complement, receiver, all disk modes, relative tuning, full load and Gram are reconstructed. No higher-l result is adopted. |
| S §3 / P §§5–6 actual conormal zeros | S.B / P §§4–5 | Same two opposite-index transverse zeros. The inverse-cube sign, differentiated remainders, anisotropic C¹ map and exact aperture mass/TV boundary estimate are retained. |
| P §2 primary symbol conventions | P §§5,7 | Precision clarification: the source paper calls ν outward in §2 but uses the inward coordinate in equation (3.4). The local decaying Fourier factor fixes the actual material-to-fluid sign -|ξ|. The scalar potential affects order minus one only. No change to the claimed symbol or theorem. |
| P §6 contraction thresholds | P §5 | Small quantitative repair: B18 §5 allowed a center error <r0/2, then §6 requested <r0/4 by taking h small. The latter is not implied by h alone for an already fixed ε. We instead choose ε with derivative/center errors <1/8 and r0/8, then h with additional errors <1/8 and r0/8. Contraction norm <3/8 and center shift <r0/4 leave strict invariance. The existential ε-then-h statement is unchanged. |
| S §2 / P §§1–3 full physical consumer | S.A / P §§6–9 | Same full reference-area Hessian, actual Sigma layer and both differentiated jumps, smooth division through rank-two zero, phase circles, connected-fluid continuation, full jump and real-energy contradiction. |
| S §4 / P §8 energy family | S.C / P §9 | Same explicit quadrupole near-large-sphere family. Spherical sign is all-mode and the non-spherical sign follows by continuity with a strict margin. Arbitrary Σ still needs EΣ(T)≠0. |
| P §§7,9 endpoint limitations | S.D / P §10 | Made exact: quantitative iteration margins are unpaid, and a fixed observation wall in the accepted strong-analytic neighborhood cannot have any distinct strictly nested legal zero-residual body. The quadrupole itself can be chosen in that neighborhood by an explicit norm bound. Arbitrary smooth observer variations need not stay there. |
| P §9 / native 4773fd3e0db8af7e | S.D / P §10 | Retained exactly as a nonphysical smooth-function diagnostic, not a scattering example. |

The primary-normal clarification and contraction-slack repair do not
change the physical geometry, frequency, incident direction or coefficient,
source linkage, complete FF4 convention, finite-positive-h requirement,
or conclusion. No further carrying gap was identified in this
independent reconstruction. That judgment is evidence for the main
agent's review; mathematical acceptance still requires the reserved
authorized gate.

The N29 rejection is respected in full. The dimension-dependent
Frobenius inequality is neither reused nor treated as valid because its
scalar specialization happens to be harmless. The weighted-port W and
extra analytic-wall target are absent from this scalar theorem. Every
new wall claim is explicitly a fixed C^j(K) convergence statement away
from the mouth, or the separately specified complete observation family.

No exact pair, enclosing zero wall, convergent iteration, general
nonzero-stationary exclusion without a transverse zero, general
arbitrary-surface sign, or original CB uniqueness result is added.
Historical C093–C095/R019 and C127/C128 successes keep their original
scopes; this packet supplies no cumulative-gain upgrade of them.


# END CHANGE_MAP.md

# BEGIN RESULT.md

# Independent C2 audit result

stage11a, 2026-10-22. AUTHOR_UNVERIFIED. No fact_submit or gate.

The complete B18 source-zero and finite-descent theorem has been
independently reconstructed in S.md and P.md. No further carrying gap
was identified after two explicit precision fixes: the primary source's
normal convention is anchored by the actual decaying half-space sign,
and the zero-persistence contraction receives sufficient slack before
ε is fixed and h is decreased. These fixes preserve the claimed theorem.

The physical reconstruction includes the complete scalar cavity
complement, exact real tuning, original unit-plane reciprocal load,
whole radiation Gram, positive receiving-solution estimate, all
transverse modes, relative aperture transfer at the same root, and
actual C¹ conormal convergence on the material wall away from the mouth.
The latter comes from bounded total variation plus mass convergence of
the exact aperture trace, not exterior-collar convergence alone.
The two finite-h conormal zeros have opposite nonzero indices.

The consumer reconstruction keeps the entire reference-area joint
Hessian, the actual Sigma source and all jumps. Smooth division through
the genuine rank-two zero, the real symbol and closed phase circles force
a constant multiplier if no negative symbol direction exists. Legitimate
connected-fluid continuation and the full observation jump then
contradict EΣ(T)≠0. A fixed finite smooth direction precedes its Taylor
parameter and gives a legal strict decrease of the whole residual,
which remains positive. The independent energy condition is paid for
the specified complete non-spherical near-large-sphere family.

The endpoint is strictly one-step. In fact the quadrupole observation
wall can be chosen inside the accepted strong-analytic sphere
neighborhood of fact c9b870abbc056ca4. A distinct strictly nested legal
root there is excluded by that fact, whatever the inner body's cavity
or topology. A convergent-root claim retaining legal limits, strict
separation, physical trace convergence and an observation limit in the
covered family would be inconsistent. General smooth observation
motions need not stay in that family. The geometric, source, energy,
Taylor and cumulative-decrease margins required by any iteration are
listed in P §10 and are not proved.

The original native evidence f15e4046bead5f9a was fetched directly and
bound exactly to all seven copied source objects: 244022 characters,
245196 UTF-8 bytes, status unverified, fact_id null. Complete accepted
statements were fetched before use, and the exact primary PDF and its
carrying proof passages were personally read. SOURCE_SCOPE.md gives
the exact ranges and limits of reading credit. CHANGE_MAP.md records
every clarification and scope boundary.

Route worth continuing: yes for review/use of the actual source-zero
and finite-descent theorem at this scope. A root obtained while keeping
the observer in the covered uniqueness family is not a viable endpoint.
Recommended next action: main may use this whole independent packet
when deciding on an authorized whole-object gate, after the currently
reserved gate slot is free. This round does not request or run that
gate and starts no iteration or successor research.

The project's original target theorem and any original CB counterpair
remain unestablished by this packet. All new mathematics remains
AUTHOR_UNVERIFIED; native publication/readback is recorded separately
in PUBLICATION.json and the mandatory round report.


# END RESULT.md

# BEGIN SOURCE_SCOPE.md

# Exact source, read, and execution ledger

stage11a, 2026-10-22. Independent author audit; no verifier verdict.

TASK.md was read first and is preserved as TASK_AT_PREPARATION.md.
Its prohibition on private memory was followed, including this worker's
own local_memory. Its no-gate direction takes precedence over the default
verification workflow: no fact_submit, retry, helper, new actor, or
automatic successor research was performed. This packet completes the
assigned audit, rather than the original project's target theorem.

## Native evidence and actual binding

The source is native gm_get f15e4046bead5f9a: kind proof_attempt,
status unverified, fact_id null. Its evidence has 244022 characters and
245196 UTF-8 bytes. The direct native return is saved in
sources/NATIVE_f15e4046bead5f9a.json. Its evidence was compared as an exact
string, including its final newline, to the task-named B18
NATIVE_GM_EVIDENCE.md; equality was true. The latter SHA256 is
40bbdf4692ef96f543134765a33ba5dff6a9024c286a78bfc82a4a0020fa30ae.

Each of the seven embedded objects was then extracted using its exact
BEGIN/END marker and compared with the corresponding source file.
All seven matched exactly, without trimming. This includes the complete
copied N29/N27 and round17 evidence. The checks and native state are
saved in SOURCE_BINDING.json. These checks are byte/provenance checks,
not mathematical verification.

Source hashes:
* B18 S.md: 54ea52013f13856e45560395f70fc51bdbdb946aff4d10503bf25cec88a398f2.
* B18 P.md: 93fd897b7e6d2af0d8f7a590ee8ad0c83981df48d2c2f6c3b83b385d0cb05170.
* N29_COMPLETE_SOURCE_EVIDENCE.md:
  a80007a8ae52bfe7f05374ad97fdac1e7fec13c87cbff77f380ce5ffdf301a32.
* ROUND17_COMPLETE_EVIDENCE.md:
  7d75e8810824612c71e2d87c1149210c5760b9796f9d3039f7e76dffa594804b.

The seven original files are copied into sources/ with B18 prefixes for
the five short B18 artifacts. They remain frozen source objects. This
worker's independent statement and proof are the top-level S.md and P.md.

## Personal reading and dependence

B18 S all 243 lines and P all 892 lines were read, along with its complete
RESULT, SOURCE_SCOPE and SELF_AUDIT. The proof was reconstructed in a
different order in this packet: actual full-space source construction
first, then kernel zero persistence, then actual finite physical consumer.
The author's self-audit was not accepted as a correctness authority.

In N29_COMPLETE_SOURCE_EVIDENCE.md, the actual carrying sections read were:
* N29 main P §§4–7, lines 457–778: geometry, complete complement, real
  tuning, original load, relative transfer and full radiation/kernel
  interfaces. General-degree claims outside the scalar use were not
  adopted.
* Embedded N27 P §§1–5, lines 1513–1821: topology, full inverse framework,
  complement, exact tuning and complete volume source/load identities.
* Embedded N27 P §§7–9, lines 1857–2007: exact full Poisson reduction,
  complete cells, cylinder blocks and the expressly unpaid interface
  before the later 10A argument.
* Embedded N27 P §10A and §11, lines 2098–2432: the receiving-solution
  coercivity, complex-parameter weighted estimate, all-mode entrance and
  exit limits, compact trace, relative Cauchy estimate at the same root,
  and exact finite physical consumer.

These are complete carrying reads for the scalar specialization, not a
claim of reading or reproving the whole general-l theorem. The full
source is preserved for provenance. N27's separate historical §10
literature discussion and N29's unused general-degree Gaunt, eigenvalue
and synthesis classifications are not new carrying inputs.

In ROUND17_COMPLETE_EVIDENCE.md, P §§2–7, lines 347–765, were read:
the full source/shape derivatives, reference-area transport, full
Hessian and symbol, whole-Sigma identities, constant-lock jump, and
all-mode spherical real sign. They were independently reconstructed in
P §§6–9; no variable-lock or general stationary exclusion from that
source is presumed.

The complete native statements of accepted facts
2c98210dc59fde04 and edce6d1507222d53 were fetched and read before use.
Only part 1 of each is used, respectively for selecting a phase-regular
port and for outgoing/source/FF4 normalization. Their full statements are
saved in sources/FACT_<id>.json. The complete accepted statement
c9b870abbc056ca4 was fetched and read for the endpoint boundary only.
Its frozen author-status prose predates its accepted native fact state;
the exact complete conclusion is applied, without expanding its strong
analytic topology to arbitrary smooth perturbations.

fact_search preceded the proof. Relevant native memory retrieval included
the exact B18 source and diagnostic 4773fd3e0db8af7e; the latter is saved
and read at its purely smooth local scope. No generic fluid-evaluation
rank was used to create a wall zero.

The task-named N29 gate's VERIFICATION.json was read in full and copied
as sources/N29_REJECTED_GATE.json. Its verdict was wrong, with one
critical matrix-norm error and two statement gaps. Its uncriticized
parts were not treated as partially accepted. The scalar setting uses
only scalar inverse estimates; no undefined weighted-port matrix W or
unspecified analytic-wall norm was inherited. Our wall limit is the
explicit C^j(K) estimate for K compactly contained in S_L minus the port.

The task-named C126–C130 source-reuse card was read for historical scope
context with a truncated combined output; no complete personal read of
that card or of its underlying historical proofs is claimed. The
C093–C095/R019, C127 and C128 mechanisms retain their stated historical
credit. This audit does not use them as unproved bridges or make a
worldwide novelty claim.

## Primary literature: exact reading and adaptation

Ravil Gabdurakhmanov, On the Dirichlet-to-Neumann operator for the
Connection Laplacian, arXiv:2112.13466v1, 2021.
Official source: https://arxiv.org/abs/2112.13466v1 .
The official arXiv record checked in this session lists only v1.
A first pair of native theorem-search queries gave adjacent results;
the precise kernel query then returned Corollary 3.5 with this title
and arXiv identifier. The searches are preserved in
sources/LITERATURE_SEARCH.json. Adjacent results were not used.

No matching 2112.13466 file was found by the targeted filename check
under the shared literature/papers directory. The exact PDF was then
downloaded into this worker's downloads/c2-independent-20261022 and
extracted once there. Actual text ranges read:
118–174 (definition and normal words), 427–695 (boundary coordinates,
Proposition 3.2 and recursion), 696–873 (Proposition 3.4, its smoothing
proof and Corollary 3.5). No whole-paper reading is claimed.

PDF SHA256:
040dbbed665e143967f677c26b22ab29c28c58bfb1f3ccee4575e14f4018451a.
Text SHA256:
91eecbed9a9adcb80dd257722c6eb14f58fc74065c5b31536e4470a5892c1332.
These independently obtained hashes agree with the author's ledger.

The scalar/trivial-connection, zero-order-potential, outgoing-inverse
and normal adaptations are explicit in P §5. In particular the paper's
§2 word “outward” and §3.4 inward-coordinate formula are not silently
identified: the derivative sign is checked by exp(-t|ξ|) in the actual
fluid half-space. We use the local factorization and smoothing mechanism,
not its compact-domain existence assertion. Kernel derivative bounds,
the imaginary radiation kernel, commutator sign, and finite oscillatory
tests are reconstructed internally. The paper is not credited with an
aperture theorem, a global energy sign, or a physical construction.

The do-not-cite/superseded section of expert_guidance/GUIDANCE.md,
lines 76–81, was read. A larger initial combined guidance display was
truncated; no whole-file personal reading is claimed.

## Execution scope

The query-memory, direct-proving, and search-math-results skills were
read and applied. The immediate-conclusions skill was read for
orientation; its shallow observations were kept inside this substantive
proof rather than manufactured as separate facts. All relevant skill
reads were at the exact developer-catalog paths.

No mathematical computation, pharos compute run, bare Python,
sub-agent spawn, verifier call, external message/publication, model,
account, Goal, controller, root route, fact backing-file, GM backing-file,
other project, C158, or private worker-memory action occurred.
Metadata hashes, text comparisons, copying task-named public source
files, and public mathematical source retrieval were the only auxiliary
operations. New mathematical publications use native gm_add only.
The contract's required worker_report/stage11a report is the sole
project-level report write.


# END SOURCE_SCOPE.md

# BEGIN SOURCE_BINDING.json

{
  "native": {
    "id": "f15e4046bead5f9a",
    "status": "unverified",
    "fact_id": null,
    "characters": 244022,
    "local_characters": 244022,
    "exact": true,
    "newline": false
  },
  "embedded_objects": [
    {
      "file": "S.md",
      "characters": 10597,
      "embedded_characters": 10597,
      "exact": true,
      "trimEnd_equal": true
    },
    {
      "file": "P.md",
      "characters": 41972,
      "embedded_characters": 41972,
      "exact": true,
      "trimEnd_equal": true
    },
    {
      "file": "RESULT.md",
      "characters": 3124,
      "embedded_characters": 3124,
      "exact": true,
      "trimEnd_equal": true
    },
    {
      "file": "SOURCE_SCOPE.md",
      "characters": 7131,
      "embedded_characters": 7131,
      "exact": true,
      "trimEnd_equal": true
    },
    {
      "file": "SELF_AUDIT.md",
      "characters": 4727,
      "embedded_characters": 4727,
      "exact": true,
      "trimEnd_equal": true
    },
    {
      "file": "sources/N29_COMPLETE_SOURCE_EVIDENCE.md",
      "characters": 125512,
      "embedded_characters": 125512,
      "exact": true,
      "trimEnd_equal": true
    },
    {
      "file": "sources/ROUND17_COMPLETE_EVIDENCE.md",
      "characters": 50286,
      "embedded_characters": 50286,
      "exact": true,
      "trimEnd_equal": true
    }
  ],
  "source_sha256": "40bbdf4692ef96f543134765a33ba5dff6a9024c286a78bfc82a4a0020fa30ae",
  "source_utf8_bytes": 245196
}

# END SOURCE_BINDING.json

# BEGIN EXTERNAL_REFS.json

[
  {
    "key": "Gab21-local-factor",
    "authors": [
      "Ravil Gabdurakhmanov"
    ],
    "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian",
    "arxiv": "2112.13466v1",
    "year": 2021,
    "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5",
    "theorem_id": "Corollary 3.5",
    "source_url": "https://arxiv.org/abs/2112.13466v1"
  }
]

# END EXTERNAL_REFS.json

