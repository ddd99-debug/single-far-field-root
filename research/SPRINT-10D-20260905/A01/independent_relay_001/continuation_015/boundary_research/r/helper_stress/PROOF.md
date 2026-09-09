# Dependencies and conventions

All identities below are derived directly. The only standard PDE foundations used are: smooth exterior Dirichlet scattering solutions are smooth up to each original smooth boundary; outgoing solutions have the usual differentiable large-radius expansion; Helmholtz solutions are analytic on open sets and satisfy unique continuation on connected open sets. The particular zero-far-field consequence needed below is also justified by spherical harmonic projection. None requires an interior nonresonance hypothesis.

We use ordinary area measure dS on the unit sphere and the exact asymptotic s=e^{ikr}F/r+O(r^{-2}). A convention using F/(4πr) or F/(ikr) would change the displayed constants. The normal ν is outward from the obstacle, whereas the inner boundary normal of a truncated exterior is −ν.

Primary literature was retrieved and read for normalization and multiplier context. SOURCES.md records the exact relevant statements and applicability boundaries. The displayed proof does not import a cloaking, shape-uniqueness, or scattering-force theorem as a black box.

# Lemma 1: stress and current conservation

## Statement

If (Δ+k²)w=0 with real k, set

\[
T_{ab}[w]=\operatorname{Re}(\partial_aw\,\partial_b\bar w)
-\tfrac12\delta_{ab}(|\nabla w|^2-k^2|w|^2),
\qquad J[w]=\operatorname{Im}(\bar w\nabla w).
\]

Then div T=0 and div J=0. On a smooth Dirichlet boundary, Tν=ν|∂νw|²/2 and J·ν=0.

## Proof

Differentiate T, summing b. The Hessian terms
Re(∂ab w ∂b bar w) cancel one half of ∂a|∇w|²; the remaining terms are
Re(∂a w Δbar w)+k² Re(∂a w bar w)=0. Also div J=Im(|∇w|²+bar w Δw)=0. The Dirichlet trace has zero tangential derivatives, so ∇w=ν∂νw there. Substitution proves the boundary formulas.

Apply these formulas to U in B_R\closure(D), where R contains D. Its boundary is the outer sphere together with all components of the original obstacle boundary. Hence

\[
\frac12Q_D=\int_{S_R}T[U]\theta\,dS,
\qquad \int_{S_R}J[U]\cdot\theta\,dS=0.
\tag{6}
\]

No mismatch set occurs in this application of the divergence theorem.

# Lemma 2: the elementary spherical endpoint calculation

## Statement

For a smooth scalar or vector amplitude a on S², as ρ→+∞,

\[
\int_{S^2}a(\theta)e^{i\rho\theta\cdot d}\,dS(\theta)
=\frac{2\pi}{i\rho}\{e^{i\rho}a(d)-e^{-i\rho}a(-d)\}+O(\rho^{-2}).
\tag{7}
\]

The same estimate is uniform on sets of amplitudes with sufficiently many bounded smooth derivatives.

## Proof

Put t=θ·d and average a around each latitude circle. The latitude average A(t), using unnormalized azimuthal integration, is smooth on [−1,1], with A(±1)=2πa(±d). Smoothness at the endpoints follows by averaging a local Taylor expansion at each pole: odd transverse terms vanish and even terms are smooth functions of 1−t². The sphere integral is ∫_{−1}¹A(t)e^{iρt}dt. Integrate by parts twice. The first endpoint term is the one in (7); the second endpoint terms and remaining integral are O(ρ^{-2}), with bounds in terms of A and its first two derivatives. This also gives the uniform version.

# Lemma 3: remainder control for the mixed flux

## Statement

In the mixed plane-wave/outgoing integrals in (6), the limiting constants are determined by s=e^{ikr}F/r and ∇s=ikθe^{ikr}F/r. Terms beyond these leading terms make a vanishing contribution after sphere integration.

## Proof

This assertion needs more than a pointwise O(r^{-2}) remainder. Fix a sphere enclosing the obstacle and use the Green representation of s outside that sphere in terms of its smooth Cauchy data. For y on this fixed compact sphere, the kernel e^{ik|rθ−y|}/(4π|rθ−y|), its y-normal derivative and its x-gradient have expansions in 1/r with smooth angular coefficients, uniform with arbitrarily many angular derivatives. These follow by Taylor expansion of |rθ−y|=r−θ·y+O(r^{-1}); compactness makes the expansions uniform. Termwise integration over the fixed source sphere gives

\[
s(r\theta)=e^{ikr}\left(\frac{F(\theta)}r+\frac{A(\theta)}{r^2}+O_{C^2}(r^{-3})\right),
\]
\[
\nabla s(r\theta)=e^{ikr}\left(\frac{ik\theta F(\theta)}r+\frac{B(\theta)}{r^2}+O_{C^2}(r^{-3})\right).
\tag{8}
\]

Products with the plane wave or its gradient, after multiplying by r² for surface measure, have an order-r leading term, an order-one correction with smooth amplitude and phase ±kr(1−θ·d), and an O(r^{-1}) remainder. Formula (7) makes the order-one oscillatory correction O(r^{-1}); the final remainder is O(r^{-1}) even in absolute value. Thus all corrections vanish. This calculation does not assign a decaying spherical-wave approximation to the nondecaying incident plane wave.

# Lemma 4: exact outgoing and mixed flux constants

## Statement

Writing p=e^{ikd·x} and U=p+s, the stress flux terms on a large sphere have limits

\[
\int_{S_R}T[p]\theta=0,
\qquad
\lim_{R\to\infty}\int_{S_R}T[s]\theta
=k^2\int_{S^2}\theta|F(\theta)|^2\,dS,
\tag{9}
\]

\[
\lim_{R\to\infty}\int_{S_R}(T[U]-T[p]-T[s])\theta
=-4\pi k\,d\operatorname{Im}F(d).
\tag{10}
\]

The analogous current flux terms are 0, k∫|F|² and −4π Im F(d).

## Proof

For p, |∇p|²=k²|p|²=k² and T[p]=k²d⊗d, whose sphere flux is zero because ∫θ=0. Similarly J[p]=kd has zero sphere flux.

For s, expansion (8) gives T[s]θ=k²θ|F|²/R²+O(R^{-3}) and J[s]·θ=k|F|²/R²+O(R^{-3}), proving their limits.

For the stress cross term use

\[
T_c=\operatorname{Re}(\nabla p\otimes\nabla\bar s+\nabla s\otimes\nabla\bar p)
-\operatorname{Re}(\nabla p\cdot\nabla\bar s-k^2p\bar s)I.
\]

Put t=θ·d. Its leading traction is

\[
T_c\theta=\frac{k^2}{R}(d+\theta)
\operatorname{Re}\bigl(e^{ikR(t-1)}\overline{F(\theta)}\bigr)
+\text{corrections handled in Lemma 3}.
\tag{11}
\]

For transparency, the three traction pieces before taking real parts are k²d p bar s, k²tθ s bar p and k²(1−t)θ p bar s. Their real parts combine to (11). Apply (7) to a(θ)=(d+θ)bar F(θ). At −d this amplitude is zero; at d it is 2d bar F(d). After multiplying by k²R and e^{-ikR}, the limit is

\[
\operatorname{Re}\left(\frac{4\pi k}{i}d\overline{F(d)}\right)
=-4\pi k\,d\operatorname{Im}F(d).
\]

The minus sign follows from Re(−i bar z)=−Im z.

For the current cross term,

\[
J_c\cdot\theta=\operatorname{Im}(\bar p\partial_rs+\bar s\partial_rp)
=\frac{k}{R}(1+t)\operatorname{Re}\bigl(e^{ikR(t-1)}\bar F(\theta)\bigr)
+\text{vanishing corrections}.
\]

Use (7) with a=(1+t)bar F. Again the −d endpoint is killed and the d endpoint is 2bar F(d), giving −4π Im F(d).

# Proposition 5: the physical identity and its strict projection

## Proof

The zero current flux in (6) and Lemma 4 yield k∫|F|²−4π Im F(d)=0, which is (1). Stress conservation yields

\[
\frac12Q_D=k^2\int\theta|F|^2-4\pi k\,d\operatorname{Im}F(d)
=k^2\int(\theta-d)|F|^2,
\]

proving (2). Taking its d component gives (3) with a nonpositive right-hand side. To obtain strict negativity when D is nonempty, observe that F cannot vanish identically. Indeed, outside a containing sphere every spherical harmonic projection of an outgoing solution is a constant times h_l^(1)(kr); zero far field forces every constant to vanish. Harmonic completeness and unique continuation on the connected exterior imply s=0 there. The boundary equation would then be p=0 on ∂D, contradicting |p|=1. Thus F is nonzero at some point and, by continuity, on an open set. The weight 1−d·θ is positive except at the single point d. Its weighted integral is therefore strictly positive.

# Proposition 6: stress is not coercive for bounded Dirichlet fields

## Proof

For any bounded smooth Ω and smooth Dirichlet Helmholtz field v, apply Lemma 1 inside Ω. This gives ∫∂Ων|∂νv|²=0 for every such eigenfunction, not just a specially symmetric one.

More generally for a smooth real vector field X, div(TX)=T:∇X, since T is symmetric and divergence free. Consequently

\[
\frac12\int_{\partial\Omega}(X\cdot\nu)|\partial_\nu v|^2
=\int_\Omega T[v]:\nabla X.
\tag{12}
\]

For X=x, tr T=−|∇v|²/2+3k²|v|²/2. Green's identity with zero Dirichlet data gives ∫|∇v|²=k²∫|v|², and (12) becomes the second equality in (4). The dilation multiplier introduces a nonzero volume term; it does not preserve a zero right-hand side.

An explicit auxiliary model uses a=π/k and

\[
v(x)=j_0(k|x|)=\frac{\sin(k|x|)}{k|x|},\qquad v(0)=1.
\]

Its power series at zero proves smoothness and the radial equation proves (Δ+k²)v=0. On |x|=a its value is zero and ∂νv=−1/a. Hence

\[
\int_{\partial B_a}\nu|\partial_\nu v|^2=0,
\quad \int_{\partial B_a}|\partial_\nu v|^2=4\pi,
\quad \int_{B_a}|v|^2=\frac{2\pi a}{k^2}.
\]

The dilation identity gives 4πa on both sides. For a unit vector d, the two hemispheres have directional boundary stresses +π and −π, respectively. Their cancellation has nonzero contributions on both sides.

To remove constant complex phase as a possible explanation, fix an orthonormal basis e_1,e_2,e_3 (one may choose e_3=d without changing the given d), and let ρ be the unique root of tan ρ=ρ in (π,3π/2). Existence and uniqueness follow from continuity and strict monotonicity of tan t−t there, whose derivative is tan²t. Put a=ρ/k and

\[
w(x)=j_1(k|x|)\frac{x\cdot e_1+i x\cdot e_2}{|x|},
\qquad j_1(z)=\frac{\sin z}{z^2}-\frac{\cos z}{z}.
\]

The apparent singularity at zero is removable. Equivalently w=−k^{-1}(∂_{e_1}+i∂_{e_2})j_0(k|x|), so Helmholtz follows by differentiation. Since j_1(ρ)=0, w is Dirichlet on the ball. Direct differentiation gives j_1'(ρ)=cos ρ≠0, hence

\[
|\partial_\nu w|^2=k^2\cos^2\rho\,[1-(\theta\cdot e_3)^2].
\]

This is nonnegative, nonconstant and not identically zero. Its vector moment is zero by antipodal oddness. The field has nonconstant complex phase: at two interior points on the e_1 and e_2 axes where j_1 does not vanish its values are respectively nonzero real and nonzero purely imaginary numbers.

Neither auxiliary field is a physical coefficient-one plane-wave total field on an original exterior. Both extend to entire Helmholtz fields and are O(1/r) at infinity. If either agreed on a nonempty open subset with such a physical total field, unique continuation on the connected exterior would force agreement at infinity, impossible because the physical total field is p+O(1/r) with |p|=1. The examples refute a reduced eigenfunction/stress positivity implication, not the original uniqueness statement.

# Proposition 7: a physical test exposing information lost by stress

## Proof

Translate D by a. Define W(x)=e^{ikd·a}U_D(x−a) on G_{D+a}. Its incident term is exactly e^{ikd·a}e^{ikd·(x−a)}=e^{ikd·x}, with coefficient one. Its scattered term is outgoing, it solves Helmholtz and vanishes on ∂(D+a). Exterior uniqueness gives W=U_{D+a}. Since |rθ−a|=r−θ·a+O(r^{-1}), its far field is exactly the one in (5). A translation preserves surface area and normals, and the normal derivative acquires only the unit-modulus scalar e^{ikd·a}; hence Q_{D+a}=Q_D directly. This also follows from (2), since the far-field intensities coincide.

Take D to be any ball and a≠0. The resulting distinct admissible obstacles have the same stress vector. They do not have equal full complex far fields: if they did, wherever F_D is nonzero one would have e^{ik(d−θ)·a}=1. By continuity on a small open patch, (d−θ)·a would be constant there. A nonzero linear function θ↦θ·a cannot be constant on an open sphere patch, so a=0, a contradiction.

# Proposition 8: substantive exponential-multiplier repair

## Statement

For a smooth bounded domain Ω, a nonzero smooth Dirichlet Helmholtz field v, a unit vector ω and τ>0,

\[
\int_{\partial\Omega}e^{\tau\omega\cdot x}(\omega\cdot\nu)|\partial_\nu v|^2
=2\tau\int_\Omega|\partial_\omega(e^{\tau\omega\cdot x/2}v)|^2>0.
\tag{13}
\]

For the radial eigenfunction in Proposition 6, with a=π/k and s=τa, the exact boundary value is

\[
4\pi\,\frac{s\cosh s-\sinh s}{s^2},
\tag{14}
\]

which is positive for every s>0 and grows like 2πe^s/s as s→∞.

## Proof

Write h=e^{τω·x} and choose X=hω in (12). Since ∇X=τhω⊗ω,

\[
B_X=\tau\int_\Omega h(2|\partial_\omega v|^2-|\nabla v|^2+k^2|v|^2).
\tag{15}
\]

Multiply Helmholtz by h bar v, integrate and take real parts. The boundary terms vanish because v=0. Integration by parts in the term ∇h·∇|v|² then gives

\[
\int h|\nabla v|^2=(k^2+\tau^2/2)\int h|v|^2.
\tag{16}
\]

Here Δh=τ²h. Thus (15) equals 2τ[A−τ²C/4], where A=∫h|∂ωv|² and C=∫h|v|². A second elementary integration gives Re∫h∂ωv bar v=−τC/2, so

\[
A-\tau^2C/4=\int h|\partial_\omega v+\tau v/2|^2
=\int|\partial_\omega(e^{\tau\omega\cdot x/2}v)|^2.
\]

This proves (13) including nonnegativity. Equality would force z=e^{τω·x/2}v to be constant along almost every line parallel to ω. Extend z by zero outside Ω, which is legitimate because z has zero Dirichlet trace; its directional derivative remains zero. A compactly supported function constant along such lines is zero. Hence equality implies v=0, proving strict positivity for v≠0.

For the ball model |∂νv|²=1/a², choose t=ω·ν. Its boundary integral is 2π∫_{−1}¹t e^{st}dt. Differentiating ∫_{−1}¹e^{st}dt=2sinh(s)/s gives (14). Positivity follows because f(s)=s cosh s−sinh s has f(0)=0 and f'(s)=s sinh s>0. Expanding the hyperbolic functions gives

\[
4\pi\frac{s\cosh s-\sinh s}{s^2}
=2\pi\frac{e^s(s-1)+e^{-s}(s+1)}{s^2}
\sim\frac{2\pi e^s}{s}.
\]

Thus the adversarial nonzero field satisfies the strengthened positive identity at every τ, including arbitrarily large τ. The positive exponential factor does not remove the sign of ω·ν on the back hemisphere, and the resulting net positive boundary term is exactly balanced by the positive bulk term. The dilation repair already gives 2k²||v||²>0. Even on the ball, where (x−0)·ν=a is everywhere positive, that repair has no zero right-hand side.

# Proposition 9: exact subtraction for a hypothetical physical equal-data pair

## Statement

Suppose the physical far fields of D₁,D₂ agree. Let V_j equal U_j on G_j and zero on closure(D_j). Differences of their quadratic fields vanish outside a sufficiently large ball. For any smooth real vector field X,

\[
\int_{\partial D_1}(X\cdot\nu_1)|q_1|^2
-\int_{\partial D_2}(X\cdot\nu_2)|q_2|^2
=-2\int_{\mathbb R^3}(T[V_1]-T[V_2]):\nabla X.
\tag{17}
\]

All integrands on the right are interpreted as differences before integration; they have compact support. In particular, for X=e^{τω·x}ω,

\[
B_{X,1}-B_{X,2}
=-2\tau\int_{\mathbb R^3}
\left(|\partial_\omega(e^{\tau\omega\cdot x/2}V_1)|^2
-|\partial_\omega(e^{\tau\omega\cdot x/2}V_2)|^2\right).
\tag{18}
\]

For X=x−x₀ the corresponding identity is

\[
B_{X,1}-B_{X,2}=-2k^2\int_{\mathbb R^3}(|V_1|^2-|V_2|^2).
\tag{19}
\]

## Proof

Zero trace makes V_j locally H¹ with gradient equal to the exterior gradient and zero inside. This assertion uses each original smooth boundary separately. The piecewise tensor T[V_j] equals its exterior tensor and zero inside. Integrating by parts across that original boundary gives

\[
\operatorname{div}T[V_j]=\tfrac12\nu_j|q_j|^2\delta_{\partial D_j}.
\]

The sign is positive: the gradient of the exterior characteristic function is ν_j times boundary measure. Since equal far fields imply U₁=U₂ outside a sufficiently large sphere, T[V₁]−T[V₂] has compact support. Distributional integration by parts against X therefore gives (17), using a compact cutoff identically one on that support if desired.

For completeness, the weighted Green calculation for (18) can be performed without multiplying a distribution by a nonsmooth function. Apply Green's identity separately in the two smooth truncated exteriors with weight h=e^{τω·x}, and subtract. The outer boundary terms cancel because the total fields and their derivatives agree there. The inner boundary terms vanish by U_j=0. Completing the square as in (16) then yields (18). With h=1 the same subtraction gives the gradient-energy difference equal to k² times the mass difference, yielding (19).

Equations (18)–(19) show precisely where the proposed repair stops. Far-field equality cancels the outer contributions. It does not make the nonconstant-multiplier boundary terms equal; they are balanced by signed bulk differences. In a hypothetical strictly nested smooth case, V₁ is the shell eigenfunction and V₂ vanishes there, so (18) simply reproduces the positive cavity identity (13), with the expected orientation reversal. No contradiction results. In the unrestricted nonnested class the volume difference has no sign. No regularity of the mismatch boundary was assumed or used.

# Scope and first unsupported implication

Equal full complex far fields give Q_{D_1}=Q_{D_2}. The difference of the directional stress identities is zero, but neither the equality nor exterior field coincidence turns it into an integral with strictly positive mismatch density. The outward normals on the different original boundaries have no common sign relative to d. Even in the favorable case of a smooth bounded Dirichlet mismatch domain, a zero vector stress is the automatic identity in Proposition 6.

The possibly nonsmooth mismatch sets in the exact target require additional care even to state a classical boundary-stress integral. No such integral has been silently applied here. The smooth ball tests already disprove the suggested reduced positivity inference, so imposing extra mismatch regularity would not repair it.

The first unresolved original-target implication remains: equal full complex physical far fields plus both exact sound-soft boundary conditions rule out a nonempty mismatch. This proof neither supplies that implication nor constructs an admissible equal-data pair. It establishes the exact physical identities and the stated limits of the momentum method.
