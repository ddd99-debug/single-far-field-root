# C122-BRIDGE-01 — R1 independent INITIAL_REPORT

This report reviews only the immutable object `results/c018_topology/T027/frozen_user_stop001/`, specifically its exact T1–T3. R1 is the newly assigned nonauthor reviewer, with no descendants. Requested model/effort: `gpt-6-astra / max`; requested `fork_context=false`; actual backend identity: **UNKNOWN**. No independent-review service, Lean build, Goal operation, Git operation, configuration change, external search, or model test was performed.

## Disposition and first unsupported arrow

| Object | R1 disposition | First unsupported carrying arrow |
|---|---|---|
| T1, exact accessible inverse-parabolic open arc | Independently supported as stated | **NONE** |
| T2, the complete finite cap family for every specified cutoff and every L in [5π,15π] | Independently supported as stated | **NONE** |
| T3, arbitrary separate ambient diffeomorphisms fixing the stipulated open access set and outer region | Independently supported as stated | **NONE** |

These dispositions follow from the reconstruction below, including the signed C033 boundary-frequency argument. They do not inherit a source label, old acceptance, another review, or a computation's pass label. The fixed algebra script is supplementary; the all-n argument is analytic and given explicitly.

No carrying mathematical error, missing physical hypothesis, or unproved implication was found in T1–T3. No new carrying repair is supplied. In particular this is **not** an `AUTHOR_REPAIR_PROPOSAL`: the calculations below reconstruct the submitted argument and unpack its stated elementary steps; they do not replace a failed step with a new theorem.

Correctness, novelty, state gain, and terminal contribution are different:

| Dimension | Finding |
|---|---|
| Correctness evidence | One new independent nonauthor reconstruction supports the exact frozen version; no service or formal-verification acceptance is claimed. |
| Targeted novelty | A specifically evaluated later compatibility for an inverse-parabolic right-angle arc, with a finite ball-like application and arc-preserving deformations. The general jet/recurrence method is already in C074/C075. See the limited comparison below. |
| State gain | An evidence-level increment for the existing frozen candidate. No newly matched original-plane field, controlled near-root, response inverse, or quantitative protected continuation interval. |
| CB/SC terminal contribution | A scoped exclusion only. The full CB and SC alternatives remain unresolved. |

The single first open physical arrow outside the reviewed object is: **obtain a complete original-plane matching or rigidity mechanism for legal pairs after the exact exposed-arc hypothesis is escaped**. The present proof gives no reduction of all CB/SC pairs to its arc.

## Exact hypotheses and objects reconstructed

Fix the original k>0, d∈S² and p(x)=exp(ik d·x), with coefficient one. Each D_j is bounded and open with one-sided C∞ boundary and connected own exterior G_j=R³\closure(D_j). Its actual U_j=p+s_j satisfies (Δ+k²)U_j=0 throughout G_j and U_j=0 on **all** of ∂D_j; only s_j is outgoing. The normalization is s_j(rω)=exp(ikr)f_j(ω)/r+O(r⁻²). Equality of data means equality of the complete complex f_j on S². T1 does not additionally require connected material or boundary; a CB application does, and an SC application additionally requires simple connectedness.

For T1 choose x₀∈R³, ℓ>0, O orthogonal, an open angular interval J of length less than 2π, and 0<δ<1. Set

Z(a,b,φ)=(ab cosφ,ab sinφ,(a²−b²)/2),

T(a,b,φ)=x₀+ℓ O Z/|Z|².

Let E be the unbounded component of G₁∩G₂. The entire product T((1−δ,1)²×J) must lie in E. The face a=1, 1−δ<b<1 is the actual wall of D₁; the face b=1, 1−δ<a<1 is the actual wall of D₂. Their common edge a=b=1 is on both own smooth walls, whose exterior sides contain the specified product. These are actual own-side smooth jets. No assertion is made about buried continuations or another common-fluid component. T1 asserts f₁≠f₂, equivalently nonzero complete H^(1/2) trace of U₁−U₂ on any enclosing sphere. There is no angular periodicity, endpoint condition, global symmetry, isolated-point version, or norm lower bound.

T2 uses exactly ε=1/20, c=21/20, the η, λ, χ, w and K_±, Φ_± defined below. Every cutoff satisfying those conditions and every L∈[5π,15π] is quantified. The physical materials are (L/k)O_d Φ_±(K_±), where O_d e₃=d, and the common enclosing sphere is ∂B_(30π/k). They are asserted distinct, smooth, ball-like, legal for CB and SC, with connected own exteriors and a real hidden bounded common-fluid component. Their original-p far fields are unequal.

For T3 fix one such L. Choose a nonempty open angular interval J₀ with compact closure in an interval J₁ of length less than 2π, and sufficiently small 0<δ_μ<w/2. In physical coordinates protect

A={ (L/k)O_d(rω): φ(ω)∈J₁, |ω₃|<δ_μ, r>c−δ_μ }.

Each Ψ_± is an orientation-preserving global C∞ diffeomorphism fixing A pointwise and fixing a neighborhood of and the region outside the enclosing sphere. The two maps may be different and arbitrarily large away from the protected set. Set D'_±=Ψ_±(D_±), and solve both physical problems anew with the same original p. T3 asserts the same individual admissibility, differentness, and unequal complete far fields. No field or boundary response is transported unchanged with a moving wall.

## Physical forward problem and the actual common jet

For a fixed individual smooth material, the complete sphere operator is diagonal on **all** spherical harmonics:

Λ_out Y_lm = k h_l^(1)'(kR)/h_l^(1)(kR) Y_lm.

The real j_l,y_l Wronskian prevents a zero denominator on kR>0. Its difference from the decaying Laplace operator with multiplier −(l+1)/R is compact H^(1/2)→H^(−1/2), since the multiplier difference is O((l+1)⁻¹). On the bounded fluid inside the sphere the form

∫(∇u·∇bar(v)−k²u bar(v))−⟨Λ_out Tr u,Tr v⟩

on H¹ functions with zero trace on every material wall is a compact perturbation of a coercive form after an L² shift. The trace/lift and compact embedding supply Fredholm index zero. For its homogeneous outgoing kernel, the imaginary Green identity gives k‖f‖²=0; full-mode Rellich and continuation in the connected own exterior give u=0. A boundary lift for −p then supplies the actual scattered solution. This is fixed-domain existence and uniqueness, without an interior-shell nonresonance assumption or a geometry-uniform inverse. The total field obeys the nonhomogeneous condition

(∂_r−Λ_out)U=(∂_r−Λ_out)p.

The old source uses far-field variable 4πf; that explains, rather than imports, its factor 1/(16π²). All calculations here use the frozen object's normalization.

Under the temporary same-data assumption, U₁−U₂=s₁−s₂ is outgoing. Outside a containing sphere its complete expansion is Σ a_lm h_l^(1)(kr)Y_lm. Its far-field coefficient in every mode is (−i)^(l+1)a_lm/k. Completeness forces every a_lm=0. Interior analyticity and connected continuation then give U₁=U₂ on E, and **only on E** initially. The same outgoing representation gives s_j=O(1/r).

Re U₁ is nonzero on every nonempty own-fluid open set. Otherwise interior continuation would make it identically zero on connected G₁, whereas along x=(2πN/k)d, outside the bounded material for large N,

Re U₁(x)=1+O(1/N).

Smooth boundary regularity follows by flattening the own wall, tangential elliptic regularity, solving for normal derivatives and iteration. A smooth extension through that own wall may represent its jets, but is not declared a Helmholtz field in the solid. On the actual quadrant the two solutions and every derivative coincide. Their true-side limits therefore give the same edge jet. Limits on the two actual faces give the two zero traces for that common jet. This uses no value of either physical field inside its opponent's material.

## C033 finite boundary order rebuilt

The exact needed statement is: a nonzero real Helmholtz solution on a connected one-sided neighborhood of a C∞ graph, smooth up to and zero on the graph, has a nonzero derivative of finite order at **each** graph point. No order uniform in points or geometry is asserted. The full source was read; its global component and angle conclusions are not substituted for this lemma.

First consider a real harmonic v in dimension N, on Ω={x_N>f(x')}, with f(0)=0, Df(0)=0, ‖D²f‖≤M, zero trace, and nonzero on every interior open set. Choose balls wholly inside the coordinate chart, so no artificial chart boundary enters. For fixed y∈Ω, write X=x−y and w=s²−|X|² on Ω∩B_s(y), and define

H=∫v²w,  I=∫|∇v|²w²,  J=∫(X·∇v)²w.

All are finite, and H>0. Sphere weights and the graph trace eliminate the relevant boundary terms. Integrating div(v∇v w²) yields

I=4∫v(X·∇v)w.

Since H'=2s∫v², integrating div(Xv²w) gives

sH'=(N+2)H+I/2.                                      (C1)

For the Rellich vector F=|∇v|²X−2(X·∇v)∇v,

div F=(N−2)|∇v|².

On the graph ∇v=(∂_νv)ν and **F·ν=−(X·ν)|∇v|²**. Thus, with

B=∫_(∂Ω∩B_s(y)) (X·ν)|∇v|²w²,

integration against w² gives

−B+4∫|∇v|²|X|²w−8J=(N−2)I.

Using I'=4s∫|∇v|²w and |X|²=s²−w yields

sI'=(N+2)I+8J+B.                                    (C2)

The plus sign in (C2) has therefore been reconstructed from the signed graph flux. It is not an omitted absolute-value boundary error. At regular radii the identities follow directly; the weighted integrals are absolutely continuous, so their integrated consequences hold across exceptional radii.

For N_y=I/H, (C1)–(C2) give

N_y'=B/(sH)+8J/(sH)−N_y²/(2s).

The first identity and Cauchy–Schwarz imply I²≤16HJ. Hence B≥0 implies N_y'≥0. In that signed range log H is convex as a function of log s, because d(log H)/d(log s)=N+2+N_y/2. Consequently

log(H(s₂)/H(s₁)) ≤ [log(s₂/s₁)/log(s₃/s₂)] log(H(s₃)/H(s₂)).       (C3)

The required sign follows from a specifically chosen center, not star-shapedness of the original wall. Fix A₀>M+1; at scale r set a=A₀r² and y=ae_N. On the graph, whose outward normal is (Df,−1)/sqrt(1+|Df|²),

(x−y)·ν=[x'·Df(x')−f(x')+a]/sqrt(1+|Df|²).

The identity

x'·Df(x')−f(x')=∫₀¹ t x'^T D²f(tx')x' dt

bounds its absolute value by M|x'|²/2. Thus the sign is nonnegative for |x|≤r. Since B_(r−a)(y)⊂B_r(0), (C1)–(C3) apply with this **fixed center for that triple of radii**, for every s≤r−a. No derivative of the moving center is inserted into (C1) or (C2).

Define G(r)=∫_(Ω∩B_r(0))v²(r²−|x|²). It is positive and increasing. Centers separated by a obey the pointwise positive-part weight comparison

(s²−|x−y|²)_+ ≤ ((s+a)²−|x|²)_+,

because on the left support |x|²−|x−y|²≤2as+a². Interchanging the centers gives the reverse comparison needed below. Choose

s₁=r/4−a,  s₂=r/2+a,  s₃=r−a.

For A₀r sufficiently small these are positive and ordered, all in the signed range, and

H(s₁)≤G(r/4), H(s₂)≥G(r/2), H(s₃)≤G(r).

Insert these in (C3). With e=A₀r,

log[G(r/2)/G(r/4)] ≤ L(e) log[G(r)/G(r/2)],

L(e)=log[(1/2+e)/(1/4−e)] / log[(1−e)/(1/2+e)].

Here L(0)=1 and L(e)≤1+Ce on a sufficiently small fixed interval. Put r_j=2^(−j)r₀ and F_j=log[G(r_j)/G(r_(j+1))]≥0. Then

F_(j+1)≤(1+CA₀r_j)F_j,

F_j≤F₀ exp(CA₀Σr_h)≤F₀ exp(2CA₀r₀)=C_*.

Therefore G(r_j)≥G(r₀)exp(−jC_*). Monotonicity interpolates a fixed lower bound G(r)≥c r^β for some finite β>0. If v had every boundary jet zero, its smooth extension (or flattened-chart Taylor remainder) would give |v(x)|≤C_m|x|^m for every m on the true side. This would imply G(r)≤C'_m r^(2m+N+2), contradicting that lower bound for large m.

For the actual three-dimensional Helmholtz u, the local lift v(x,t)=exp(kt)u(x) is harmonic in dimension four. The graph is independent of t, so it retains the same Hessian bound; v is nonzero on every interior open set. An infinite jet of zeros for u would give one for v. This proves the exact finite-order statement used here. It changes neither the physical source nor the field domain. In particular the proof needs no uniform doubling constant over material families.

The remainder of C033 was read as well. Its tangential-sheet lemma uses a smooth divided-difference function on an accumulating open set, followed by finite order and uniqueness for harmonic-polynomial Cauchy data on a plane. Its component and rational-angle deductions are consistent with, but are not additional carrying premises for, T1–T3.

## Kelvin transform, full metric and gauge independently derived

Write X=(1/ℓ)O^T(x−x₀), κ=kℓ, and u(X)=U₁(x₀+ℓOX) on the actual common patch. Then (Δ_X+κ²)u=0 and its incident part is exactly

exp(ik d·x₀) exp(iκ(O^Td)·X).

No incident amplitude or physical k,d has been retuned. For R=|Z| and I(Z)=Z/R², define v(Z)=R^(−1)u(I(Z)). The inversion Jacobian is R^(−2)Q, Q=I₃−2ZZ^T/R²; Q is orthogonal, QZ=−Z, and

Δ_Z I_i=−2Z_i/R⁴,  Δ_Z R^(−1)=0.

The second-derivative chain-rule term in Δ(u∘I) is R^(−4)(Δ_Xu)∘I. Multiplication by R^(−1) gives R^(−5)Δ_Xu. The first-derivative chain term is −2R^(−5)Z·∇_Xu, whereas the product-gradient term is +2R^(−5)Z·∇_Xu. They cancel exactly. Thus

Δ_Zv=R^(−5)(Δ_Xu)∘I,  (Δ_Z+κ²R^(−4))v=0.           (K1)

For the stated parabolic parametrization,

Z_a=(b cosφ,b sinφ,a), Z_b=(a cosφ,a sinφ,−b),

Z_φ=(−ab sinφ,ab cosφ,0).

Their pairwise dot products vanish, and their squared lengths are a²+b², a²+b² and a²b². Hence the **full three-dimensional** metric and density are

ds²=(a²+b²)(da²+db²)+a²b²dφ²,  sqrt(det g)=(a²+b²)ab.

Also R²=a²b²+(a²−b²)²/4=(a²+b²)²/4. With a,b>0,

Δ_Zv=[v_aa+a^(−1)v_a+v_bb+b^(−1)v_b]/(a²+b²)+(ab)^(−2)v_φφ.

Multiplying (K1) by a²+b² and substituting v=(ab)^(−1/2)W uses, separately for t=a,b,

(∂_t²+t^(−1)∂_t)(t^(−1/2)F)=t^(−1/2)[F_tt+F/(4t²)].

The gauge has no φ dependence. Therefore the exact equation is

W_aa+W_bb+(a^(−2)+b^(−2))W_φφ

+[(a^(−2)+b^(−2))/4+16κ²/(a²+b²)³]W=0.             (K2)

There are no first normal derivatives and no missing mixed metric derivatives. Both multipliers R^(−1) and sqrt(ab) are smooth positive and the coordinate maps are smooth diffeomorphisms near a=b=1. Neither the inversion center nor a solid is reached. The same equation applies to w=Re W, and its finite nonzero full order is equivalent to that of Re U₁ at the corresponding point.

## Full transverse recurrence and the all-n obstruction

Let x=1−a, y=1−b, so x,y>0 is the actual quadrant. Write P_j(φ,x,y) for the homogeneous degree-j transverse Taylor coefficient of w. These are finite smooth jets; no infinite Taylor series is presumed convergent. Taking true-side differentiated PDE limits yields exact coefficient identities. The zero faces make every P_j vanish on both axes.

Put K=κ²>0. The coefficients needed at the first later resonances are obtained from

a^(−2)+b^(−2)=2+2(x+y)+3(x²+y²)+O₃,

16K/(a²+b²)³=2K+6K(x+y)+9K(x²+y²)+24Kxy+O₃.

For the second expansion write (a²+b²)/2=1+z with z=−(x+y)+(x²+y²)/2 and use (1+z)^(−3)=1−3z+6z²+O₃. In particular the mixed coefficient is **24K**, not zero. Thus the transverse degree-zero, one and two coefficient operators are

T₀=2∂_φ²+1/2+2K,

T₁=(x+y)(2∂_φ²+1/2+6K),

T₂=(x²+y²)(3∂_φ²+3/4+9K)+24Kxy Id.                (J1)

Suppose some transverse coefficient function is not identically zero on J. Pick a smaller connected interval J_* compactly contained in J where this is so, and choose the **least degree n whose coefficient is not identically zero on that interval**. Every lower coefficient, and every φ derivative of each lower coefficient, vanishes identically there. This is not selection of a pointwise minimum and makes no constant pointwise-order assumption.

The first equation is Δ_perp P_n=0. A homogeneous harmonic polynomial of degree n is r^n(C(φ)cos(nθ)+A(φ)sin(nθ)); its two axis values force C=0 and sin(nπ/2)=0. The zero faces also exclude degrees zero and one. Consequently

P_n=A(φ)H_n, H_n=r^n sin(nθ), n≥2 even, A not identically zero.    (J2)

Here θ is the transverse polar angle; it is independent of the spatial azimuth φ. At the next degree Δ_perp P_(n+1)=0, and an odd-degree harmonic polynomial with both zero axes is zero. Hence P_(n+1)=0.

At degree n of the PDE,

Δ_perp P_(n+2)=−(T₀A)H_n.

Since Δ_perp(r²H_n)=4(n+1)H_n and the zero-axis harmonic kernel at degree n+2 is one-dimensional, the complete solution is

P_(n+2)=−(T₀A)r²H_n/[4(n+1)]+B(φ)H_(n+2),          (J3)

where B is an **arbitrary smooth function**, not a constant or a deleted harmonic freedom.

The next equation is

Δ_perp P_(n+3)=−T₁P_n.

Its right side generally is nonzero. The odd-degree zero-axis Laplacian map is injective and has equally sized polynomial domain and target, so there is no justification or need to set P_(n+3)=0. What matters at transverse PDE degree n+2 is

Δ_perp P_(n+4)=−T₀P_(n+2)−T₁P_(n+1)−T₂P_n

=−T₀P_(n+2)−T₂P_n.                                (J4)

No P_(n+3) term is possible: Δ_perp lowers degree by exactly two; every other term in (K2) preserves or increases transverse degree, and there is **no first normal derivative**. The vanished term in (J4) is T₁P_(n+1), for the already proved reason P_(n+1)=0. This degree count is the essential check, independent of any guessed parity of P_(n+3).

To display all surviving φ derivatives, let α=1/2+2K. Substitution of (J3) into (J4) gives

Δ_perp P_(n+4)

=r²H_n{[4A''''+4αA''+α²A]/[4(n+1)]−3A''−(3/4+9K)A}

−H_(n+2)(2B''+αB)−24KAxyH_n.                       (J5)

Thus A'', A'''', B'', the full free B and the tangential part of T₁ were all retained before the projection. At a fixed φ write P_(n+4)=r^(n+4)f(θ), with f(0)=f(π/2)=0. Green's identity gives

∫₀^(π/2) sin((n+4)θ)[f''+(n+4)²f]dθ

=[sin((n+4)θ)f'−(n+4)cos((n+4)θ)f]₀^(π/2)=0.

The first two terms of (J5) have sine frequencies n and n+2, respectively; they are orthogonal to n+4 on this quadrant because all these integers are even. The radial part of T₂ has only frequency n. The only surviving term is

0=−24KA(φ) I_n,

I_n=∫₀^(π/2)sin((n+4)θ)cosθ sinθ sin(nθ)dθ.          (J6)

This integral can be evaluated for **every** even n≥2. For q divisible by four,

J(q)=∫₀^(π/2)sin(2θ)cos(qθ)dθ

=1/(2+q)+1/(2−q)=4/(4−q²),

using product-to-sum and cos((2±q)π/2)=−1. Since both 4 and 2n+4 are divisible by four,

I_n=(1/4)[J(4)−J(2n+4)]

=(1/4)[−1/3+1/((n+1)(n+3))]

=−n(n+4)/[12(n+1)(n+3)]<0.                         (J7)

Therefore (J6) forces A identically zero, contradicting its selection. No coefficient P_j can be nonidentically zero on any such interval, so all are identically zero on J. Their smooth φ derivatives also vanish. This is flatness of the **entire full jet**, not merely a transverse truncation.

Every step uses finitely many derivatives through n+4, at each candidate finite n. There is no convergence step, finite-mode replacement, integration in φ, periodicity of φ, or boundary condition at either endpoint of J. An amplitude may vanish or be flat at individual φ values without affecting the argument, because minimality was chosen on an interval and the contradiction holds pointwise for the whole coefficient function.

## T1 closes on the actual physical field

Same data supplies the actual common smooth jet and the two genuine zero faces. The coordinate/gauge computation gives (K2) for w=Re W with K>0. The preceding recurrence forces every full jet to vanish along the arc. But C033, applied to the nontrivial Re U₁ in its own smooth exterior chart, gives a finite nonzero full jet at each own-wall point. A smooth diffeomorphism and nonzero smooth multiplier preserve finite order. This is the contradiction proving T1.

For the equivalent sphere statement, an outgoing difference with zero complete Dirichlet trace on an enclosing sphere is zero outside it by the same homogeneous exterior uniqueness, hence has zero far field. Conversely zero far field gives zero outside a containing sphere and by continuation in the exterior of either enclosing sphere gives zero trace there. No incident part survives in U₁−U₂. Equality in hidden fluid was never used.

## T2: complete finite geometry and original-source bookkeeping

Define η(s)=0 for s≤1 and η(s)=∫₁^s(s−v)exp[−1/(v−1)]dv for s>1. Then η''>0 there, η'≥0, η is C∞ and flat at 1, and η→∞. With

ω(q)=(2q₁,2q₂,1−|q|²)/(1+|q|²),

V={(q,t):t²+η(|q|²)<1},

K_+={(1+εt)ω(q):(q,t)∈V},  K_-={ (y₁,y₂,−y₃):y∈K_+ },

the set V is bounded and convex: η is convex nondecreasing and |q|² is convex. Its boundary gradient is (2η'(|q|²)q,2t), which is nonzero on level one. If t=0, η=1 forces |q|>1 and η'>0. On the boundary,

(q,t)·∇(t²+η(|q|²))=2t²+2|q|²η'(|q|²)>0.

Thus the radial boundary parametrization is smooth and single-valued, and V and its closure are ball-like. Since 1+εt>0 and bounded q stays away from the missing stereographic pole, the displayed map is a smooth coordinate diffeomorphism on a neighborhood of closure(V). It maps the **whole** smooth boundary, including the joining rim. K_± are bounded smooth one-sided ball-like materials with connected boundary and simple connectedness.

The cutoff assumptions are exactly: λ∈C∞, 0≤λ≤1, λ=1 on [1/2,3/2], λ=0 on r≤1/4 and r≥2, L_λ=sup|λ'|<∞;

w=min(1/1000,1/[100(1+L_λ)]);

χ is even C∞, 0≤χ≤1, χ=1 for |μ|≤w/2 and χ=0 for |μ|≥w.

Set Φ_±(rω)=[r±c μχ(μ)λ(r)]ω, with the origin fixed. Their radial derivatives obey

∂_rρ_±≥1−cwL_λ>1−c/100=1979/2000>0.

Each ray therefore maps increasingly onto itself, with positive radius away from zero. The determinant sign is that of ∂_rρ_±, since the angular coordinate is unchanged; unbounded angular derivatives do not invalidate this finite smooth diffeomorphism claim. Identity near zero removes any origin-coordinate issue. Identity outside B₂, plus ray monotonicity, gives global smooth inverses. Hence D_±^dim=Φ_±(K_±) preserve all individual topology and wall regularity.

Own exterior connectivity is also physical. In a supported cap direction the initial material occupies one radial interval inside [1−ε,1+ε]. A fluid point above it can go radially to a free outer sphere; one below it can go to a free inner sphere. Directions near the missing pole are absent from the cap and connect these spheres. At a cap-edge direction, the possible degenerate interval is a boundary point, which is excluded from the own fluid, and the same inward/outward alternatives hold. Reflection and Φ_± carry those paths homeomorphically. Thus every own exterior is connected; no common-fluid connectedness is inferred.

All initial material radii lie in (1−ε,1+ε), where λ=1. For μ≥0 the K_+ radial interval is exactly (1−ε,1+ε); the reflected statement holds for K_- at μ≤0. For small μ>0 put

F(μ)=1−sqrt(1−η((1+μ)/(1−μ))),  s=cμχ(μ).

F is positive and flat at zero. This formula exists throughout 0≤μ≤w/2: since μ≤1/2000, η((1+μ)/(1−μ))≤2/1999²<1, using exp[−1/(v−1)]≤1. The actual four radial walls for μ>0 are

D_+ outer c+s, inner 1−ε+s;

D_- outer c−εF−s, inner 1−ε+εF−s.

The reflected formulas apply for μ<0. The opposing flat corrections have not been set to zero. On 0<μ<w/2 the exposed outer D_+ face is exactly r=c(1+μ); on −w/2<μ<0 the exposed outer D_- face is exactly r=c(1−μ). At μ=0, r=c, the outward normals are proportional to e_ρ−e₃ and e_ρ+e₃. They are transverse and orthogonal; each individual wall remains smooth.

For |μ|<w/2, every r>c(1+|μ|) lies above both radial intervals and has a free radial path all the way to infinity. These points are in the actual unbounded common exterior. On setting X=y/c, the inversion chart gives

|X|=2/(a²+b²), μ=(a²−b²)/(a²+b²).

At a=1,b<1, |X|=1+μ with μ>0, which is the D_+ face. At b=1,a<1, |X|=1−μ with μ<0, which is the D_- face. For a,b<1,

|X|−(1+|μ|)=2[1−max(a²,b²)]/(a²+b²)>0.

Choosing a sufficiently small product keeps |μ|<w/2 and gives exactly T1's actual faces and common access, with ℓ=cL/k and O=O_d.

Differentness is not a limit argument. At μ=w/4>0 and r=c, the point is inside D_+, since cμ≤21/80000<2ε, and outside D_-, whose outer radius is strictly below c. Reflection gives the opposite witness.

The hidden-fluid assertion is likewise actual. All material radii are greater than or equal to

1−ε−cw≥18979/20000>9/10.

Thus the ball r<9/10 is common fluid. But cw≤21/20000<ε, so the union of the materials contains the **entire sphere r=1 in its interior**: use the D_+ full cap interval for μ≥0 and the D_- interval for μ≤0. Any path from the central ball to infinity crosses that solid sphere. Its common-fluid component is bounded. This component remains part of both actual own-exterior problems; same data was not used to equate fields there.

Finally every dimensionless material radius is ≤c+cw≤21021/20000<11/10. Therefore for all L≤15π the entire physical pair lies inside radius (33π/2)/k<30π/k. The physical incident, expressed in y coordinates, is exactly exp(iL y₃), since O_d e₃=d. The physical k,d and unit coefficient stay fixed; κ=cL>0 is a coordinate parameter. Applying T1 proves the unequal full far fields for every L and every allowed cutoff. No thin-shell estimate or numerical scattering calculation is used.

## T3: arbitrary finite corrections preserve the needed actual channel

A global diffeomorphism maps each material, its closure, entire boundary, and entire complementary exterior homeomorphically. It preserves the individual ball topology, simple connectedness, one-sided smoothness, and each connected own exterior. Since Ψ_j is the identity outside and near Σ, injectivity prevents an interior material point from being sent to an exterior point already fixed by Ψ_j; the corrected materials remain inside Σ.

If Ψ fixes A pointwise, no point outside A can map into A, because every point of A already has itself as its unique preimage. Hence

Ψ(D)∩A=D∩A.

Choose the chart product small enough around the shorter interval J₀ that its faces and corner lie in A. Both original sheets, their one-sided material memberships and their distinct normals there are unchanged. Their common-fluid product and every outward radial path through its directions remain in A all the way to infinity. Thus the product belongs to the **new** unbounded common exterior, irrespective of changes elsewhere or changes in hidden common components.

If the two corrected materials coincided, their smooth boundary would have one tangent plane at a protected edge point, contradicting the two preserved transverse tangent planes. They remain distinct. Re-solving their full original-p problems and applying T1 establishes T3. This proof has no small-deformation requirement, and none is silently substituted for pointwise fixation of A.

## Targeted prior comparison and wording scope

The statements of C074 req1/req2, C075 req1/req2, C076 and C077 were read in full. The specific C074 req2 transport proof and the C075 recurrence/degenerate-scope modules were read as detailed in READ_SCOPE. They are provenance/comparison sources, not proof-by-label dependencies.

For the present physical circle radius R_c=cL/k, with t=e_φ and n₁=(e_ρ−e_z)/sqrt(2), n₂=(e_ρ+e_z)/sqrt(2), one computes τ=⟨n₁',n₂⟩=0 and κ₁=κ₂=−1/(sqrt(2)R_c). To check the normal wall jets independently, put h=(X+Y)/sqrt(2), z=(Y−X)/sqrt(2) in

(R_c+h)²+z²−R_c sqrt((R_c+h)²+z²)−R_c z=0.

The expansion through degree three is

sqrt(2)R_c X+3(X²+Y²)/4+XY/2+(X+Y)(Y−X)²/(4sqrt(2)R_c).

Substituting X=a₂Y²+a₃Y³ yields a₂=−3/(4sqrt(2)R_c), a₃=1/(16R_c²). Reflection gives b₂=a₂, b₃=a₃. The flat opposing corrections do not change these finite jets.

Consequently the old undivided orthogonal identity τA'+τ'A/2=(n+1)(a₃−b₃)A reduces to 0=0 here. C074's nowhere-zero-twist period consequence does not apply. C075's general every-resonance recurrence **does** encompass the method of computing later conditions, and its proof already selects coefficient functions on a contact interval. Its finite-order twist-zero matching theorem excludes identically flat twist from that classification. Its explicit ninth-wall example has τ=s, a straight contact curve and a cubic defect 1/6, rather than the present geometry.

C075's compared circular exclusion, C076's rotational collar and C077's finite-character collar use π/3 or 2π/3 sectors with zero quadratic/cubic coefficients in their stated frame and further explicit source/orbit conditions. Those statements are not direct applications to this π/2 arc with nonzero quadratic coefficients. This statement comparison does not certify all claims in the unread portions of their proofs.

The accurate limited description is an **evaluated application of an existing general recurrence method**, with an explicit mass-dependent coefficient and an open-arc physical application; it is not a new general recursion, finite-order principle, or whole-CB obstruction. Relative to the selected statements, the evaluated inverse-parabolic arc and the specified cap/deformation application are not already stated. Exhaustive repository priority and world novelty remain UNKNOWN. In particular no novelty verdict follows from a changed name or an old acceptance label.

No noncarrying wording defect requiring a correction was identified. For reuse, “all jets zero” must retain its actual smooth finite-jet meaning; it is not analyticity across the walls. “Ball-like” is established by the explicit topological parametrization and is enough for all claimed connectedness/simple-connectedness conclusions. “Any finite correction” must retain **fixing the specified open A and outer region**. Removing those qualifiers would create a different, unsupported theorem.

## READ_SCOPE and EXPOSURE

Every required main file was read in full; C033 was read in two bounded chunks covering lines 1–150. The source binding's old FULL/PARTIAL fields were **not** copied as R1's reading claims. R1's independently generated `READ_LOG.jsonl`, `READ_SCOPE.md`, and `INPUT_BINDINGS.json` record actual local hashes and semantic ranges separately. The exact table appended below is part of this report.

An aggregate tool output while reading prior files was truncated. The affected C075 req1 region was reread explicitly at lines 75–166; combined with the displayed outer chunks, the actual covered module is lines 1–208. No unread suffix is counted as full. Heading-only navigation in C074 req2/C075 req1/C075 req2 was also visible; headings outside the recorded semantic ranges are navigation only.

Before this INITIAL_REPORT was frozen, R1 did **not** read `C122_INTERRUPTION_REVIEW_AND_BRIDGE_SCOPE.md`, any current peer report or verdict, the lead's new mathematical conclusions, any other new role directory, or any external “no error found” opinion. The task's formulas and the frozen author's proof were visible, as required; this is independent reconstruction of a supplied candidate, not a claim of deriving the same theorem without seeing the candidate.

Actual status-label exposure includes `AUTHOR_RESEARCH`, `INDEPENDENT_REVIEW_NOT_RUN_USER_STOP`, `NOT_SUBMITTED`, historical “complete proof/new content” headings, and historical configuration/status prose within the required bindings and prior statements. None was a mathematical premise. C033's original top-level component assertions were also visible; the finite-order lemma was rebuilt instead of inferred from them.

No new public retrieval was performed and no private material was uploaded. Known memory/search/fresh denials were neither retried nor bypassed. Ordinary local read/write operations and the saved fixed exact Node script were the only computational work. The first script's transverse-coefficient check encoded both sides directly; it was strengthened in the separately preserved `exact_checks_v2.js` to derive the truncated inverses before squaring. Both source versions and their actual outputs remain available. This was a diagnostic improvement, not a repair of the mathematical object. The initial unavailable Python command returned exit code 1 with no version output; it was not used for any mathematical result.

## Reproducibility, binding, and operational completion

Reproduce the exact supplementary algebra with `node results/c018_topology/T027/resume_bridge001/R1/exact_checks_v2.js` from the generation workspace. The script uses exact BigInt rational arithmetic, no packages, no filesystem access, no scanning, and no floating PDE computations. The all-even-n integral and C033 frequency argument are proved above, not certified by finitely many numerical cases.

The four specified primary hashes were independently checked against the local bytes and match exactly:

| Frozen file | SHA256 |
|---|---|
| STATEMENT.md | e4ef8c628356a9ce8e7711662a8bd7d1ca69d993d4b33f3eedc1ba418f127d22 |
| PROOF.md | 9fd9dac2e39df629847215c4a97f72d17bba169cecd9e8e8f4e52ce6afa5953a |
| GEOMETRY.md | a851a8db3cfa2a3ff5a72ed111bd20e15796d60dcf032cb8ac80fce7b6461193 |
| C033_COMPLETE.md | afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c |

Hash equality binds this review to a version; it does not prove that version. The remaining actual input hashes and ranges are appended below, and `INITIAL_REPORT_BINDING.json` separately binds the final bytes of this report. Frozen old files were never edited. All new writes are confined to R1's assigned output directory. No canonical status is promoted by this reviewer.

At handoff there are no owned descendant contexts and no owned pending tool requests; all invoked local commands returned. Legacy/global backend queues are UNKNOWN and untouched. R1's assigned initial reconstruction is complete and ready for the lead to join/close. No Goal pause, root closure, publication, or next-stage authorization is claimed.

Terminal verdict: **CHECKPOINT**.


## Appended exact read bindings

# R1 actual semantic READ_SCOPE and exact input binding

Bound at 2026-10-07T05:40:13.3773032Z. Hashing and semantic reading are separate columns.

F/ means results/c018_topology/T027/frozen_user_stop001/. A/ means data/c018_topology/T027/refs/resume_bridge001/. Ranges are inclusive lines of the exact local UTF-8 file.

| Input | Actual SHA256 | Semantic read | Use |
|---|---|---|---|
| A/BOUNDARY.json | 48868ae4fc57cd1093824c2eb39a8c0e1dc398e307bdb2a9cc59c3bf4091aad2 | FULL 1-34 of 34 | Authorization / task / operational boundary |
| A/C122_BRIDGE_RESUME_AND_REVIEW_TASK.md | 9a7fd81d4257b71cb7e85220ca0f7e81bfc789d53906afd488542296209175e4 | FULL 1-200 of 200 | Authorization / task / operational boundary |
| A/USER_AUTHORIZATION.md | 4324c403bcc9691735d59fff2d1c902a9243f7359b2c0031669d28bccc989ed6 | FULL 1-13 of 13 | Authorization / task / operational boundary |
| F/C033_COMPLETE.md | afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c | FULL 1-150 of 150 | Carrying finite-order and regularity/continuation source; independently reconstructed |
| F/DEPENDENCIES.md | d11e8a18cc15a9f01d13592e63af42b7648ff27ad2493a7fbe9999d3feed2b05 | FULL 1-24 of 24 | Frozen candidate, dependency statement, or byte/provenance binding |
| F/FORWARD_SETUP.md | 91b6d54182589dc6349fce5ee65f4f60f766aa97b14541f6625eb3201446e874 | FULL 1-20 of 20 | Frozen candidate, dependency statement, or byte/provenance binding |
| F/FROZEN_BINDING.json | 2f1523003227e70205bfe44033d374fbd126d588681a14e5fb502b1a2feaa614 | FULL 1-120 of 120 | Frozen candidate, dependency statement, or byte/provenance binding |
| F/GEOMETRY.md | a851a8db3cfa2a3ff5a72ed111bd20e15796d60dcf032cb8ac80fce7b6461193 | FULL 1-86 of 86 | Frozen candidate, dependency statement, or byte/provenance binding |
| F/PRIOR_SCOPE.md | d2c574ac04675b34b6f4cffc542672d57758b5049d616481e2f4bdb8775b42a7 | FULL 1-32 of 32 | Frozen candidate, dependency statement, or byte/provenance binding |
| F/priors/C074_req1_statement.md | 33e6bd3239722c94a3f076440c4e5a9c11548ce1ae7c74fe4da5879488e74500 | FULL 1-74 of 74 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C074_req2_proof.md | 05c0a1a90811b52c642c087e50a613f2613e0a2ceaad9191fc336883dc243bfc | PARTIAL 1-95 of 719 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C074_req2_statement.md | 15be9ba134827deec4c3dd17b476b5c387104f9a365e929d290a15796f00a0a5 | FULL 1-64 of 64 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C075_req1_proof.md | 5bf593141ae59c1ac4ffdc2093ae9a25c3ce45df0bbd707c8017f987034a464d | PARTIAL 1-208 of 501 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C075_req1_statement.md | 73cf5c4ddeefab4f1b48ccbeed495f39df0890492c3e9b454ac353fc3a36179c | FULL 1-84 of 84 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C075_req2_proof.md | 89a14f7ef01234857b9c582758837a0df9e808d564417ab001b4cdee540f7de5 | PARTIAL 1-108 of 701 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C075_req2_statement.md | a23d464e745d128a939576f61bbfd7d7acb132ea3880ef1b343a8e3f83eed387 | FULL 1-54 of 54 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C076_statement.md | 57b5b114f0db026f913bb7df09c85548826f983d4634896eb2e17e88eadeb8c9 | FULL 1-70 of 70 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C077_statement.md | aad9beabf27ead4970c09d7a32d59e93a2687cbb972e1538c7831df32de7ac20 | FULL 1-61 of 61 | Targeted prior comparison only; not a carrying proof premise |
| F/priors/C096_forward_source.md | b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319 | PARTIAL 204-277 of 360 | Selected standard forward-source module; no nested/shared-wall theorem imported |
| F/PROOF.md | 9fd9dac2e39df629847215c4a97f72d17bba169cecd9e8e8f4e52ce6afa5953a | FULL 1-92 of 92 | Frozen candidate, dependency statement, or byte/provenance binding |
| F/SOURCE_BINDING.json | d052b6d10d6d01ee12692161bfb872e1c9769285d93209b1e2d7be971eef8739 | FULL 1-174 of 174 | Frozen candidate, dependency statement, or byte/provenance binding |
| F/STATEMENT.md | e4ef8c628356a9ce8e7711662a8bd7d1ca69d993d4b33f3eedc1ba418f127d22 | FULL 1-52 of 52 | Frozen candidate, dependency statement, or byte/provenance binding |

FULL is this reviewer's own reading claim, not the prior SOURCE_BINDING's label. C033 was read1-100 and101-150; FROZEN_BINDING1-110 and111-120; SOURCE_BINDING1-100 and101-174. All required main files are FULL.

The prior-proof aggregate output was truncated; the affected C075 req1 lines75-166 were explicitly reread, restoring complete semantic coverage of1-208. Heading-only navigation outside listed prior ranges is exposure only.

Not read as proof bodies: C074_req1_proof.md, C076_proof.md, C077_proof.md, unread suffixes of the PARTIAL files, PACKAGING_STATUS.md, current peer reports, current lead conclusions, other new role directories, and the excluded interruption-review document. Hashes for unread listed artifacts seen inside the old manifest are declarations only and are not represented here as local semantic reads.

No new external source is imported. All listed sources are inside the generation workspace.
