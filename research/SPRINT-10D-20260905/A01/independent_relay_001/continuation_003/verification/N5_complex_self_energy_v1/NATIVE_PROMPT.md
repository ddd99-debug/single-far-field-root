Run_id: 20260908T145156Z_d7656d3dc1bf. Statement: # C003-LAYER-STRONG: matching full complex self-energies does not supply the hidden sign

Fix the originally prescribed k>0 and d∈S², p(x)=e^{ikx·d}, and Φ_k(x,y)=e^{ik|x-y|}/(4π|x-y|). For a smooth density ρ on a smooth surface Σ, let S_Σρ be its outgoing single layer, F_Σρ(θ)=(4π)^(-1)∫_Σe^{-ikθ·y}ρ(y)ds_y, and Q_Σ(ρ)=∫_Σ(S_Σρ)overline(ρ)ds.

There exist two explicitly specified distinct admissible obstacles D_1,D_2, each a union of two disjoint balls, and explicit smooth surface densities η_j on Σ_j=∂D_j, with the following properties. Their outgoing fields s_j=S_{Σ_j}η_j solve Helmholtz on their respective complete exteriors, and their common nonzero far field A is exactly the same complex function for both. Both total fields p+s_j have the original coefficient-one incident plane wave. In addition both full complex scalar identities

Q_{Σ_j}(η_j)=-4π overline(A(d)),  j=1,2,

hold, not merely their imaginary optical-theorem parts. These are the exact scalar identities satisfied by the physical single-layer sources when the entire sound-soft boundary condition holds. Nevertheless the compact difference V=s_1-s_2 satisfies

∫_{R³}(|∇V|²-k²|V|²)dx>0.

The difference solves Helmholtz away from the four sphere boundaries, with no volume source. At least one of the two complete sound-soft boundary conditions p+s_j=0 on ∂D_j fails. Thus this is an exact countertest to deriving a nonpositive difference form from the stated PDE, radiation, common-data and full complex scalar self-energy conditions. It is not a physical equal-data obstacle counterexample and does not resolve the original fixed-plane-wave target.
. Proof:
# A swapped two-cluster layer construction with exact complex self-energy matching

RH_MODE=RETHLAS_ONLY. This complete scoped candidate strengthens the separately frozen C003-LAYER construction. It retains the prescribed k,d and incident coefficient one, and tests the additional full complex self-energy constraint rather than silently replacing it by the scalar optical theorem. All fields remain explicitly auxiliary unless their full physical boundary condition is checked below.

# Definitions and elementary dependencies

Use Φ_k, S_Σ, F_Σ, Q_Σ and p from statement.md. An outgoing field has expansion e^{ikr}F(θ)/r+O(r^{-2}). Let q(V)=∫_{R³}(|∇V|²-k²|V|²)dx for compactly supported H¹ fields. The pairing Q is linear in its potential and conjugate-linear in its density.

For smooth densities, the layer is continuous across its surface, is smooth from each face, and has distributional source (-Δ-k²)S_Σρ=ρδ_Σ. These facts follow from the fundamental-solution equation and its locally integrable surface singularity. Piecewise integration by parts for a continuous piecewise Helmholtz field gives only normal-derivative jump sources. An entire outgoing distributional Helmholtz solution is zero: elliptic regularity makes it smooth, its imaginary Green flux on any large sphere is zero, its outgoing far-field norm therefore vanishes, and Rellich followed by unique continuation gives zero. These are the exact standard uniqueness hypotheses used below (real k>0, no interior source for the difference, outgoing at infinity). No inverse-scattering theorem or unproved physical sign is imported.

The elementary one-dimensional Dirichlet Poincaré inequality on (-b,b) is ||h||²≤(2b/π)²||h'||² for h∈H¹_0(-b,b). We apply it to slices of a zero extension from a ball to the cube (-b,b)³. No claim that the original obstacles have a size or spectral restriction is made: the two small-ball unions are merely the explicitly chosen auxiliary geometry.

# lemma C003-S1: the full complex scalar condition and radiation identity

## statement
If a density η on ∂D satisfies p+Sη=0 on the entire boundary, then Q(η)=-4π overline(Fη(d)). For every smooth layer density, Im Q(η)=k||Fη||².

## proof
Under the stated boundary condition,

Q(η)=-∫_{∂D}p overline(η)ds=-overline(∫_{∂D}e^{-ikd·y}η(y)ds_y)=-4π overline(Fη(d)).

For the radiation identity, the real and imaginary parts of Φ are real symmetric kernels, and their complex-density quadratic forms are real. Thus Im Q is the quadratic form with kernel Im Φ. Use

Im Φ_k(x,y)=k/(16π²)∫_{S²}e^{ikθ·(x-y)}dS_θ

and Fubini. The result is k times the squared L² norm of Fη with the displayed normalization. This identity holds for unions of disjoint surfaces as well. It does not imply the full boundary condition from the scalar equality.

# lemma C003-S2: a positive compact radial mode and its split sources

## statement
Set a=1/(2k), b=1/k, and t_0=1/2. Define the continuous radial function

v(r)=a sin(kr)/(r sin t_0) for 0≤r≤a;
v(r)=a sin(k(b-r))/(r sin t_0) for a≤r≤b;
v(r)=0 for r≥b,

with the removable value v(0)=1/(2 sin t_0). Put σ_a=2k cot t_0 and σ_b=-k/(2 sin t_0), constant densities on ∂B_a and ∂B_b. Let A_0=S_{∂B_a}σ_a and B_0=-S_{∂B_b}σ_b. Then A_0-B_0=v and both split fields have the same constant nonzero far field f_0=cos(t_0)/k. Also q(v)=2π cot(t_0)/k>0.

## proof
The radial formulas solve Helmholtz in B_a and in the annulus, are regular at zero, and have traces v(a)=1 and v(b)=0. Direct differentiation gives

v'(a-)-v'(a+)=k[cot(ka)+cot(k(b-a))]=2k cot t_0=σ_a,
v'(b-)=-ak/[b sin t_0]=-k/(2 sin t_0)=σ_b.

Since v is continuous and zero outside b, it belongs to H¹_0(B_b). Piecewise integration by parts gives (-Δ-k²)v=σ_aδ_{∂B_a}+σ_bδ_{∂B_b}. Subtracting S_{∂B_a}σ_a+S_{∂B_b}σ_b yields an entire outgoing Helmholtz solution, hence zero. This proves A_0-B_0=v and proves that the sources are surface-supported only.

For a constant density σ on ∂B_R, direct angular integration gives the constant far field σR² sin(kR)/(kR). Applying this formula to σ_a at a and -σ_b at b gives, respectively,

2k cot t_0 · a² · sin t_0/t_0=cos t_0/k,
[k/(2 sin t_0)] · b² · sin(1)=cos t_0/k.

The equality uses sin(1)=2 sin t_0 cos t_0. This proves the common f_0>0. Integrating by parts separately in the ball and annulus, the boundary trace at b is zero, and the only nonzero energy boundary term is the derivative jump at a times its trace one. Therefore

q(v)=4πa²σ_a=2π cot t_0/k>0.

# lemma C003-S3: swapping the two clusters matches complex self-energies

## statement
Choose any unit e perpendicular to d, and put c=(4π/k)e. Let A_c(x)=A_0(x-c), B_c(x)=B_0(x-c), and v_c(x)=v(x-c). Define

D_1=B_a(0)∪B_b(c),  D_2=B_b(0)∪B_a(c),
w_1=A_0+B_c,  w_2=B_0+A_c.

The smooth densities for w_1,w_2 on the respective boundaries are ρ_1=(σ_a,-σ_b) and ρ_2=(-σ_b,σ_a), with components in the displayed ball order. The obstacles are distinct and admissible. The fields have common nonzero far field

F(θ)=f_0(1+e^{-ikθ·c}), F(d)=2f_0,
N:=||F||²=8πf_0².

Their full complex self-energies agree, Q_{Σ_1}(ρ_1)=Q_{Σ_2}(ρ_2)=Q, with Im Q=kN>0. Their compact difference W=w_1-w_2=v-v_c has q(W)=4π cot(t_0)/k>0.

## proof
The distance between the centers is 4π/k>2b, so the two balls in each obstacle are disjoint. Each union is a bounded nonempty open set with smooth, in fact analytic, sphere boundaries and a one-sided local interior. The exterior of two disjoint closed balls is path connected: a path can be routed around the finitely many balls and joined to a containing outer sphere. The obstacles differ, for example in the annulus around zero between a and b.

The stated densities are constant and smooth on each boundary. Their layers solve Helmholtz throughout their respective complete exteriors and are outgoing. Translation multiplies a far field by e^{-ikθ·c}. By C003-S2 each summand has far field f_0, giving the common F. Since c·d=0, F(d)=2f_0≠0. Moreover

||F||²=f_0²∫_{S²}(2+2cos(kθ·c))dS_θ
       =8πf_0²[1+sin(k|c|)/(k|c|)]=8πf_0²,

as k|c|=4π.

The isometry I(x)=c-x carries Σ_1 onto Σ_2 and transports the density ρ_1 to ρ_2. Indeed it exchanges the inner sphere at zero with the inner sphere at c and exchanges the outer sphere at c with the outer sphere at zero, preserving their respective density constants. The double-integral expression for Q has integrand Φ(x,y)ρ(y)overline(ρ(x)); Φ depends only on |x-y|. Changing both variables by I in this double integral proves equality of the complete complex numbers Q_1 and Q_2, not just their imaginary parts. C003-S1 and the nonzero common far field give Im Q=kN>0 and Q≠0.

Finally W=(A_0-B_0)-(A_c-B_c)=v-v_c. Its two compact supports lie in disjoint closed balls, so their energy cross terms vanish. Consequently q(W)=2q(v)=4π cot t_0/k>0. Distributionally its sources lie only on the four sphere boundaries.

# lemma C003-S4: exact physical scalar matching and unavoidable full-boundary failure

## statement
Let Q,F,N be those above. Set

λ=-4π overline(F(d))/Q,  η_j=λρ_j,  s_j=λw_j,  A=λF.

Then λ≠0, both full complex scalar identities Q_{Σ_j}(η_j)=-4π overline(A(d)) hold, and q(s_1-s_2)=|λ|²(4π cot(t_0)/k)>0. At least one complete boundary condition p+s_j=0 on Σ_j fails.

## proof
Nonzero F(d) and Q show λ≠0. Multiplying λQ=-4π overline(F(d)) by overline(λ) gives

|λ|²Q=-4π overline(λF(d)).

The left side is precisely Q_{Σ_j}(η_j) for each j. This proves both full complex scalar equalities. Their imaginary parts include Im A(d)=k||A||²/(4π) by C003-S1. The difference is λW, giving the strictly positive energy claimed. The total fields p+s_j have exactly the original prescribed incident plane wave with coefficient one, and their scattered far fields are both A.

Suppose both complete boundary conditions held. For a ball of radius R≤b=1/k, a Helmholtz solution h with zero Dirichlet trace must vanish. To check this without a hidden resonance exclusion, extend h by zero to the cube of side 2R about its center. The one-dimensional Poincaré inequality along one coordinate gives

||h||²≤(2R/π)²||∇h||².

Green's identity for its homogeneous Helmholtz equation gives ||∇h||²=k²||h||². Since 2kR/π≤2/π<1, both norms must vanish. This holds separately on every ball component.

The layers are smooth interior Helmholtz fields in each of their own obstacle components, and p is entire. Thus the assumed zero traces force p+s_1=0 throughout D_1 and p+s_2=0 throughout D_2 by this nonresonance argument. The point zero lies in both interiors. Subtracting there would give

0=s_1(0)-s_2(0)=λ[v(0)-v(-c)]=λ/(2 sin t_0)≠0,

because |c|>b. This contradiction proves that the two complete boundary conditions cannot both hold. The inference accounts explicitly for the interior eigenfunction gauge; the chosen small balls have no such gauge at k.

# theorem C003-LAYER-STRONG

## statement
For every prescribed k>0,d∈S² there exist the explicit distinct admissible two-ball-union obstacles and smooth layer densities specified above such that their coefficient-one plane-wave total fields have exactly the same nonzero scattered far field and both satisfy Q_{Σ_j}(η_j)=-4π overline(A(d)), while their compact scattered-field difference has strictly positive Helmholtz energy and has only surface sources. At least one complete sound-soft boundary condition fails. These are auxiliary fields, not an original physical equal-data pair.

## proof
C003-S2 gives the exact radial source and positive energy. C003-S3 supplies admissible geometry, complete exterior PDEs, common nonzero data and equal full complex self-energies. C003-S4 supplies the exact scaling, verifies all scalar identities at the original incident normalization, and proves the necessary boundary failure. C003-S1 identifies the full complex scalar equality as a consequence of the physical boundary condition, clarifying precisely which condition has been tested.

## scope limitations and first unproved line
The scoped construction is complete. It rules out deriving the nonpositive hidden difference form from the displayed PDE, radiation, common-data and full complex scalar conditions alone. It does not refute the same sign restricted to actual physical zero extensions. The first open physical arrow remains whether the full pointwise/whole-interior cancellation for the original prescribed single plane wave excludes a distinct admissible pair or permits an exact one.

## reproducibility
Every radius, center separation, density and scaling is given exactly. Different choices of e⊥d all satisfy the proof without altering k,d or incident amplitude. Q is a specified nonzero finite surface integral; no numerical estimate is used to define λ or verify its identities. Its nonvanishing follows from the exact value Im Q=8πcos²(1/2)/k. Reproduce the radial derivatives, spherical far-field integral, reflection change of variables, and scalar multiplication. No package or numerical certificate is required. The exact statement.md and this complete proof are the native verification inputs; preserve the actual response without modifying either candidate.


Use AGENTS.md to verify the above proof for the statement.