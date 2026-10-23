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
