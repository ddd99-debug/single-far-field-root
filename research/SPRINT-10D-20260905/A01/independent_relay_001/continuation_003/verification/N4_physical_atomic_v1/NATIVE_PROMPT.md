Run_id: 20260908T144105Z_bfeffe38035f. Statement: # C003-ATOMIC: physical common-input kernels need not regularize distributions

For every fixed k>0 there exist two disjoint nonempty bounded obstacles D_1,D_2 in R³, each with a real-analytic boundary diffeomorphic to S² and connected exterior, and a nonzero positive finite atomic distribution T on S², such that the physical sound-soft far-field operators satisfy

F_{D_1}T=F_{D_2}T=0.

More precisely, T can be chosen as (1/2)∑_{m=1}^M q_m(δ_{ν_m}+δ_{-ν_m}), where ν_m∈S²∩Q³, q_m are positive rational numbers and ∑q_m=1. Its entire incident field is P(x)=∑q_m cos(kν_m·x). The obstacles are exact translates under a period of P, and the physical scattered field for P is identically zero for both. In particular T is not an L² density, so the implication that the distributional kernel of F_{D_1}-F_{D_2} consists only of L² densities is false even for actual admissible smooth obstacle operators.

The statement is an existence construction with exact inequalities, not a numerical certificate. The incidence P is a finite standing-wave sum and is not the prescribed coefficient-one plane wave exp(ikx·d), for any d∈S². The original full fixed-plane-wave uniqueness/counterexample problem is not resolved.
. Proof:
# Exact periodic nodal obstacles with a finite atomic incident density

RH_MODE=RETHLAS_ONLY. This complete scoped counterexample tests the proposed regularity of the common-input kernel for actual physical obstacle operators. It does not replace the original coefficient-one single-plane-wave target. No theorem from an external paper is used as a premise.

# Definitions and elementary dependencies

On the unit sphere use normalized measure dμ=dS/(4π). For a finite angular distribution T, H[T](x)=T_ν(e^{ikx·ν}). In particular H[δ_ν](x)=e^{ikx·ν}. The sound-soft far-field operator F_D applied to a finite atomic distribution means the corresponding finite linear combination of its full complex plane-wave far-field columns. By linearity and exterior Dirichlet uniqueness this is the far field of the physical scattered solution for H[T]. The same normalization is used on both obstacles; all fields constructed below have scattered part identically zero.

We use compactness of S², density of rational numbers, continuity of integrals on finite partitions, the intermediate value theorem, and the real-analytic implicit function theorem. The latter states that if a real-analytic function f(r,ω) vanishes at (r_0,ω_0) and ∂_r f(r_0,ω_0)≠0, then its zero set near that point is a unique real-analytic graph r=R(ω). Exterior Dirichlet uniqueness says an outgoing Helmholtz solution on a connected smooth obstacle exterior, with zero Dirichlet trace and no incident field, is zero; Green's imaginary flux identity, Rellich outside a ball and unique continuation give this statement, without excluding interior eigenfrequencies. Only uniqueness of a solution already explicitly supplied is needed here.

# lemma C003-A1: a rational finite cosine approximation

## statement
There are finitely many ν_m∈S²∩Q³ and positive rational weights q_m summing to one such that, for

C(y)=∑q_m cos(ν_m·y),  J(y)=sin(|y|)/|y|,  J(0)=1,

both sup_{|y|≤4}|C(y)-J(y)|<1/100 and sup_{|y|≤4}|∇C(y)-∇J(y)|<1/100 hold. Also C(0)=1 and (Δ+1)C=0 everywhere.

## proof
The elementary spherical integral is J(y)=∫_{S²}cos(ν·y)dμ(ν). For y≠0 rotate y to an axis and integrate (1/2)∫_{-1}^1cos(|y|t)dt; at zero use continuity. Differentiation under this integral gives the gradient identity.

Rational unit vectors are dense in S²: the stereographic formula

(u,v)↦(2u,2v,1-u²-v²)/(1+u²+v²)

has rational coordinates for rational u,v and has dense image, with the omitted pole supplied by a limit (the pole itself is rational). Choose a finite δ-net of rational unit vectors with δ=1/2000. Assign each point of S² to the first net center within distance δ, giving a finite measurable partition E_m, with centers ν_m. Remove zero-measure cells and let a_m=μ(E_m)>0; then ∑a_m=1.

For |y|≤4 and ν,ν_m∈S² at distance less than δ,

|cos(ν·y)-cos(ν_m·y)|≤4δ,
|ν sin(ν·y)-ν_m sin(ν_m·y)|≤δ+4δ=5δ.

The second inequality is a Euclidean vector bound, from adding and subtracting ν_m sin(ν·y). Therefore replacing the integral by ∑a_m cos(ν_m·y) has uniform value error at most 4δ and uniform gradient error at most 5δ. Pick positive rational q_m summing to one with ∑|q_m-a_m|<1/1000. Such weights exist by density of rational points in the finite probability simplex: approximate the first M-1 coordinates sufficiently closely and choose the last as the rational remainder, retaining strict positivity. Replacing a_m by q_m adds at most 1/1000 to both bounds, since the cosine magnitude and each gradient magnitude are at most one. Hence the final bounds are at most 3/1000 and 7/2000, respectively, each strictly below 1/100. Finally ∑q_m=1 gives C(0)=1, and each unit-direction cosine solves Helmholtz. No limit field is being used as the final incidence: after making this finite choice, C is a fixed finite sum.

# lemma C003-A2: an exact analytic nodal sphere

## statement
For any finite sum C supplied by C003-A1 there is a unique real-analytic function R:S²→(5π/6,7π/6) with C(R(ω)ω)=0. The set

D_*={0}∪{rω:ω∈S²,0<r<R(ω)}

is a bounded nonempty open set with real-analytic boundary diffeomorphic to S² and connected exterior. C vanishes on its entire boundary.

## proof
Let j(r)=sin r/r. At r_-=5π/6 and r_+=7π/6,

j(r_-)=3/(5π)>21/110>1/100,
j(r_+)=-3/(7π)<-3/22<-1/100,

using 3<π<22/7. On the whole interval [r_-,r_+], cos r≤-√3/2<-4/5 and |sin r|≤1/2. Hence

r cos r-sin r≤-(4/5)r+1/2<-3/2,
r²<(11/3)²=121/9,
j'(r)=(r cos r-sin r)/r²<-27/242.

The estimates of C003-A1 apply on this shell because r_+<11/3<4. They give C(r_-ω)>0 and C(r_+ω)<0 for every ω, and

∂_r C(rω)<-27/242+1/100<0

throughout the shell. The intermediate value theorem and strict monotonicity produce a unique root R(ω). Since C is real analytic and this radial derivative is nonzero, the real-analytic implicit function theorem makes R analytic in each sphere chart. Uniqueness makes these local functions agree. Compactness and the strict bounds give a positive analytic radial graph globally.

The graph ω↦R(ω)ω is injective, is an analytic immersion (its tangential derivative has the nonvanishing tangential component R times the tangent vector), and has the radial projection as its inverse. Thus it is an embedded real-analytic sphere. The set D_* contains B_{r_-}, is contained in B_{r_+}, and is open; near the origin it contains a ball, and away from the origin openness follows from the continuous radial inequality. Its only boundary is this graph, with the indicated one-sided local definition. Its exterior is connected: every exterior point can be joined radially outward to a sphere of radius larger than r_+, and such a sphere is connected. No assertion that C has no additional zeros inside D_* is needed for the obstacle boundary or its exterior scattering problem.

# lemma C003-A3: exact periodic physical realization for the finite sum

## statement
For every fixed k>0 the preceding finite choice yields two disjoint admissible obstacles and a nonzero finite atomic T as in statement.md, with exactly zero physical scattered fields for both.

## proof
Choose a positive integer L such that every coordinate of every Lν_m is an integer; this is possible since there are finitely many rational coordinates. With e_1=(1,0,0), define

P(x)=C(kx),  t=(4πL/k)e_1,
D_1=k^{-1}D_*,  D_2=D_1+t.

Every phase increment kν_m·t=4πL(ν_m)_1 is an integer multiple of 2π, so P(x+t)=P(x) identically. The obstacles have real-analytic boundaries, are nonempty and bounded, and have connected exteriors by C003-A2 and translation/scaling. Their containing balls have radius r_+/k=7π/(6k), while their center separation is 4πL/k>2r_+/k. Thus they are disjoint and distinct. These operations do not alter the fixed k: the physical field P is explicitly written at this k.

The field P vanishes on ∂D_1 by construction and on ∂D_2 by exact periodicity. It is an entire Helmholtz solution. For the incident field P, choosing u^s=0 therefore satisfies the Helmholtz equation on each complete exterior, the entire Dirichlet boundary condition, and the outgoing condition. Exterior uniqueness makes it the physical scattered field, so both complete complex far fields vanish exactly.

Let

T=(1/2)∑q_m(δ_{ν_m}+δ_{-ν_m}).

Then H[T](x)=P(x). This is a nonzero positive measure of total mass one supported on a finite set, hence is not represented by any L²(S²) density: every individual atom has positive mass whereas a measure with an L² density has zero mass on a point. Combining repeated directions does not change this conclusion. Linearity identifies the physical scattered far fields with F_{D_j}T. Thus F_{D_1}T=F_{D_2}T=0 and T is a non-L² distribution in the common-input kernel.

Finally P is real-valued everywhere and P(0)=1. For any unit d and k>0, the coefficient-one plane wave e^{ikx·d} takes nonreal values, for example at x=πd/(2k). Consequently P is not that incident plane wave. The construction makes no claim of equal far fields for that original incidence.

# theorem C003-ATOMIC

## statement
For every fixed k>0 there exist two disjoint nonempty bounded obstacles D_1,D_2 in R³, each with a real-analytic boundary diffeomorphic to S² and connected exterior, and a nonzero positive finite atomic distribution T on S², such that the physical sound-soft far-field operators satisfy F_{D_1}T=F_{D_2}T=0. One can choose T=(1/2)∑q_m(δ_{ν_m}+δ_{-ν_m}), with rational unit ν_m and positive rational q_m summing to one. The exact incident field is P(x)=∑q_m cos(kν_m·x), and the obstacles are translates by an exact period of P. The original fixed coefficient-one plane-wave problem remains unresolved.

## proof
Choose the finite rational approximation by C003-A1, the exact nodal radial graph by C003-A2, and its periodic translated copy by C003-A3. That lemma verifies every physical condition for the stated standing-wave incidence and proves the distributional-kernel claim. It also proves explicitly why the original incident-wave condition is not met.

## scope limitations and first unproved line
The scoped theorem is complete. It disproves general distribution-to-L² regularization of common-input kernels for actual smooth obstacle operators. It does not assert that a single Dirac input δ_d lies in the common kernel for distinct obstacles. That single prescribed atomic input, with coefficient one and no other incident waves, remains the original open implication. No result here is promoted to an original counterexample.

## reproducibility
The construction is exact and existential: choose a finite rational δ-net and rational simplex weights satisfying the displayed inequalities, fix that finite choice, and define the boundary by its unique analytic radial root. The explicit uniform error bounds, strict radial derivative, rational common denominator and translation formula verify the result for every such choice. No numerical approximation is used as a physical equality; approximation is used only to obtain strict inequalities, after which the chosen finite field and its entire boundary zeros are exact. No computation or installed package is required. Submit this full proof with statement.md to the native verifier and preserve its actual response.


Use AGENTS.md to verify the above proof for the statement.