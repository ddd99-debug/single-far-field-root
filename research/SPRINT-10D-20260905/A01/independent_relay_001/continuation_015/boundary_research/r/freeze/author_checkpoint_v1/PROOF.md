# Author checkpoint: global stress and physical spatial continuation

This file is incomplete for the original terminal problem. No verifier acceptance is claimed.

# Part I: complete stress calculation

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


# Part II: physical spatial tests and global traction recovery

# Global spatial reconstruction attempts and their exact boundary

This is an author research derivation, not an accepted proof of either original alternative. The complete original target is reproduced at the end of the assembled PROOF.md. All k and d below are the prescribed ones, with incident coefficient exactly one.

## Conventions and foundational dependencies

Write p(x)=exp(ik d·x), U_D=p+s_D, q_D=∂νU_D, where ν points from D into its connected exterior. Normalize s_D(rθ)=exp(ikr)F_D(θ)/r+O(r⁻²). Ordinary surface area is used. Replacing this normalization by a common nonzero factor changes constants, not any equality assertion.

The foundational PDE facts used are the following. At real k>0, the outgoing exterior Dirichlet problem for a bounded smooth obstacle with connected exterior is uniquely solvable for smooth boundary data, including disconnected obstacle components; its solution is smooth up to each original boundary. A distributional solution of the constant-coefficient Helmholtz equation on an open set is smooth and real analytic there; a solution zero on an open subset of a connected open set is zero throughout. A zero far field for an outgoing solution outside a ball implies zero there: project onto spherical harmonics, whose outgoing radial factors are h_l^(1)(kr), and use their nonzero leading outgoing coefficients. These are standard foundations, not an imported obstacle-uniqueness theorem. The input itself prescribes the physical solution.

We also use the elementary Fourier inversion identity on Schwartz functions and the one-variable holomorphic identity theorem. Their particular compact-distribution application is proved below. No theorem from the staged angular constructions is a premise.

# lemma root:physical-ball-expansion

## statement

Let 0<x≤1 and a=x/k. For D=B_a(0), put t=k|y| and z=(y/|y|)·d. The exact physical expansion is

\[
U_a(y)=e^{ikd\cdot y}-\sum_{l=0}^{\infty}(2l+1)i^l
\frac{j_l(x)}{h_l^{(1)}(x)}h_l^{(1)}(t)P_l(z),\qquad |y|>a.
\tag{R1}
\]

The far field extends to the complex quadric Q={ζ∈C³:ζ·ζ=1} by

\[
F_a(\zeta)=\frac{i}{k}\sum_{l=0}^{\infty}(2l+1)
\frac{j_l(x)}{h_l^{(1)}(x)}P_l(\zeta\cdot d).
\tag{R2}
\]

The dot product in Q is bilinear. The functions in (R2) are entire functions of the scalar ζ·d. These are infinite identities, not finite-mode matching.

## proof

The regular radial functions have the convergent series

\[
j_l(t)=t^l\sum_{m=0}^{\infty}
\frac{(-t^2/2)^m}{m!(2l+2m+1)!!}.
\tag{R3}
\]

The second real radial solution is determined by y_0(t)=−cos(t)/t, y_1(t)=−cos(t)/t²−sin(t)/t and y_{l+1}=(2l+1)y_l/t−y_{l-1}; h_l^(1)=j_l+i y_l. These functions solve t²f''+2tf'+(t²−l(l+1))f=0. Substitution of the series, or induction using the recurrence, verifies the assertions. The exact finite outgoing formula is

\[
h_l^{(1)}(t)=(-i)^{l+1}\frac{e^{it}}{t}
\sum_{m=0}^{l}\frac{(l+m)!}{m!(l-m)!}\left(\frac{i}{2t}\right)^m.
\tag{R4}
\]

For completeness, after writing h=e^{it}Q_l(t), its ODE is Q_l''+2iQ_l'+2Q_l'/t+2iQ_l/t−l(l+1)Q_l/t²=0. Adjacent powers in (R4) cancel using the factorial coefficient ratio. Its leading large-t term is (−i)^(l+1)e^{it}/t, which fixes the outgoing normalization. The standard-library exact-arithmetic script checks these cancellations for degrees 0–16; the factorial-ratio argument proves every degree.

These displayed special-function identities agree with the official NIST DLMF formulas: paper_id=NIST_DLMF, theorem_id=10.53.1 (R3), theorem_id=10.49.1 and 10.49.6 (R4), theorem_id=10.51.1 (the three-term recurrence), arXiv id=not applicable. The complete identities and their domains are stated here, with derivations above. References: https://dlmf.nist.gov/10.53.E1, https://dlmf.nist.gov/10.49.E6, https://dlmf.nist.gov/10.51.E1. Web formula pages were read; direct local TeX retrieval failed with HTTP 403, which is recorded rather than described as a successful download.

Expanding e^{itz} in Legendre polynomials gives Σ(2l+1)i^l j_l(t)P_l(z). One derivation uses Rodrigues' formula for P_l and integrates ∫_{−1}¹e^{itz}P_l(z) dz by parts l times; expanding the exponential then gives the coefficient 2i^l j_l(t). Smooth harmonic convergence justifies the expansion. On t=x, each coefficient in (R1) cancels, so the trace is zero. Each scattered mode is outgoing. The estimates in the following lemma justify convergence on and outside the sphere and the extraction of its far field; alternatively apply the fixed enclosing-sphere representation after solving the convergent boundary series. Exterior uniqueness identifies (R1) with the physical field. Since −i^l(−i)^(l+1)=i, (R4) gives the sign in (R2).

For ζ on Q, the boundary representation gives F(ζ)=−(4π)⁻¹∫∂D e^(−ikζ·y)q_D(y)dS. This is holomorphic. Equality with (R2) for real ζ determines equality on Q: in a complex chart around a real sphere point, its real sphere is an open real two-dimensional slice, and the one-variable identity theorem applied in each coordinate proves local equality; connected analytic continuation on Q gives global equality. The estimates below also directly give an entire scalar series in (R2).

# lemma root:ball-growth-and-continuation

## statement

For the actual physical ball B_(1/k)(0), there is a constant C such that, for A=1+2|ζ·d|,

\[
|kF(\zeta)|\le C(1+A)e^{2\sqrt A}\quad(\zeta\in Q).
\tag{R5}
\]

For every 0<x≤1, the physical scattered field of B_(x/k)(0) has a single-valued real-analytic continuation to R³\{0}, and its only real nonremovable singular point is 0.

## proof

For 0<x≤1, the terms in (R3) alternate and strictly decrease in magnitude; the ratio is x²/[2(m+1)(2l+2m+3)]≤1/6. Thus 0<j_l(x)≤x^l/(2l+1)!!. Also y_0(x)<0 and y_1(x)<y_0(x)<0. If y_l,y_{l-1}<0 and |y_l|>|y_{l-1}|, the recurrence gives

\[
|y_{l+1}(x)|=\frac{2l+1}{x}|y_l(x)|-|y_{l-1}(x)|
>2l|y_l(x)|\quad(l\ge1).
\]

Therefore |y_l(x)|≥c_x 2^(l−1)(l−1)! for l≥1, where c_x=|y_1(x)|>0. In particular, the denominator in (R1) never vanishes.

The Legendre recurrence implies |P_l(z)|≤(1+2|z|)^l. Indeed with A=1+2|z|, 2|z|/A+1/A²≤1, and P_0=1, |P_1|≤A starts the induction. At x=1 we also have (2l+1)!!≥l!, so

\[
(2l+1)\left|\frac{j_l(1)}{h_l^{(1)}(1)}P_l(z)\right|
\le C\frac{(l+1)^2 A^l}{(l!)^2}.
\]

The l=0 term is absorbed in C. Let S(A)=Σ A^l/(l!)². Since binom(2l,l)≤4^l, S(A)≤exp(2√A). Also Σl²A^l/(l!)²=A S(A), and (l+1)²≤2(l²+1). Summing proves (R5), including uniform convergence on compact complex sets.

To continue the spatial field, reverse the finite sum in (R4). The ratio of the absolute coefficient with m=l−s to the one with m=l, including the t powers, is

\[
\frac{(2l-s)!l!}{(l-s)!s!(2l)!}(2t)^s\le\frac{(2t)^s}{s!}.
\]

It follows for t>0 that

\[
|h_l^{(1)}(t)|\le e^{2t}(2l-1)!!\,t^{-l-1}.
\tag{R6}
\]

For l=0 the same bound follows directly. Combining (R6) with the preceding bounds cancels (2l+1)(2l−1)!!/(2l+1)!! and bounds the absolute l-th term of the scattered series on a real annulus ε≤t≤M by

\[
\frac{C_x e^{2M}}{\epsilon}
\frac{(x/(2\epsilon))^l}{(l-1)!},\qquad l\ge1.
\tag{R7}
\]

On a real sphere |P_l(z)|≤1. Fixed-order angular derivatives grow at most polynomially in l; this follows either from the spherical harmonic eigenvalue equation or from the differentiated polynomial formulas in smooth sphere charts. Radial derivatives in (R4) introduce only polynomial factors in l and fixed powers of ε⁻¹, with a constant depending on the derivative order and annulus. Thus the series and all derivatives converge uniformly on each such annulus. It solves Helmholtz there and hence is real analytic. It agrees with the original exterior field by (R1), and defines its single-valued continuation on the entire punctured real space.

The spherical average of the continued scattered field is exactly

\[
-\frac{j_0(x)}{h_0^{(1)}(x)}h_0^{(1)}(t)
=\frac{i j_0(x)}{h_0^{(1)}(x)}\frac{e^{it}}{t}.
\]

Its coefficient is nonzero because 0<x≤1. The average is unbounded as t→0, so the center is not removable. There are no other real singular points by the annular convergence.

To justify the radiation limit and the far-field extraction used in (R1)–(R2), fix t_0>0. Formula (R4) gives, uniformly for t≥t_0, |t e^(−it)h_l^(1)(t)|≤Σ_(m=0)^l (l+m)!/[m!(l−m)!(2t_0)^m]≤e^(2t_0)(2l−1)!!t_0^(−l). The same coefficient bound as in (R7) is summable after multiplying by the scattered coefficients. Dominated convergence therefore permits the outgoing leading-term limit term by term. For the Sommerfeld derivative, differentiating the finite polynomial gives an extra factor at most l+1 and a factor 1/t; the corresponding dominating series is still summable. Thus the summed scattered field is outgoing with precisely (R2), independently of any finite truncation.

# proposition root:physical-adversarial-tests

## statement

Neither a linear exponential support indicator on the complex observation quadric nor the real singularity locus of the full continued physical scattered field determines an unrestricted physical obstacle. These failures occur within the actual smooth sound-soft class, with the original k,d and incident coefficient.

## proof

Choose real orthonormal e_1,e_2 perpendicular to the given d and set ζ_t=d+t(e_1+i e_2). Then ζ_t·ζ_t=1, Im ζ_t=t e_2 and ζ_t·d=1. For the ball B_(1/k), (R2) is constant on this entire line. The constant is nonzero since

\[
\operatorname{Im}F(d)=\frac1k\sum_{l=0}^{\infty}(2l+1)
\frac{j_l(1)^2}{j_l(1)^2+y_l(1)^2}>0.
\]

Consequently (kt)⁻¹log|F(ζ_t)|→0, while the support function of that ball in direction e_2 is 1/k. More generally (R5) gives sublinear exponential growth along every path with |ζ_t|=O(t). Thus changing the transverse direction or taking their supremum does not repair a linear-rate support formula.

This is not an artifact of the special complex line. On the usual path ζ_t=√(1+t²)d+i tω, ω⊥d, the Legendre argument is real ≥1. The identity P_l(1+s)=Σ_(m=0)^l binom(l,m)binom(l+m,m)(s/2)^m shows P_l≥1. Every real coefficient of i j_l/(j_l+i y_l) is negative, so the real part of F on this path has magnitude bounded below by its nonzero degree-zero term. Combining that lower bound with (R5) gives exactly lim t⁻¹log|F(ζ_t)|=0.

For the singularity-locus claim, take the two physical balls with radii 1/k and 1/(2k). The preceding lemma gives precisely the same real singularity locus {0} for both. Their far fields are different: their degree-zero Legendre coefficients have imaginary parts sin²(1)/k and sin²(1/2)/k, respectively, and sin is strictly increasing on [0,1]. Thus this is a counterexample to recovering a boundary from singularity locations, not an equal-far-field obstacle pair. The complete singular germ contains more information than its location.

No coordinate transformation of the target was used. Dimensionless x=ka and t=kr are notation for evaluating exact formulas at the prescribed k. The basis e_1,e_2,d is chosen at the already fixed direction, and the coefficient-one plane wave is unchanged.

# lemma root:nonvanishing-boundary-cauchy-data

## statement

For a nonempty original admissible obstacle, q_D cannot vanish identically on any nonempty relatively open subset of ∂D. In particular the set where |q_D|>0 is dense in ∂D.

## proof

If q_D=0 on a boundary patch, use a smaller ball meeting only that original smooth patch. Extend U_D by zero to the obstacle side inside the ball. Both its Dirichlet value and its normal derivative vanish there, so integration by parts against compactly supported test functions has no surface term. The extension solves Helmholtz distributionally throughout the ball. Elliptic regularity and unique continuation make it zero on both sides. Unique continuation on the connected original exterior then makes U_D identically zero there, contradicting U_D=p+O(1/r), |p|=1. This uses smoothness of the original boundary, not analyticity of that boundary. Continuity of q_D and the just-proved absence of an open zero patch imply density.

# lemma root:traction-support

## statement

Define the compactly supported vector measure and scalar distribution

\[
M_D=\nu|q_D|^2\,dS|_{\partial D},\qquad L_D=\operatorname{div}M_D.
\]

Then supp L_D=∂D. For the empty obstacle both supports are empty.

## proof

By definition ⟨L_D,φ⟩=−∫∂D |q_D|²∂νφ dS, so its support is contained in the boundary. Given any boundary point and any neighborhood, the preceding lemma provides a smaller patch in it where q_D is nonzero. In a tubular neighborhood of this patch use signed distance ρ increasing in the ν direction and take φ=ρ χ(ρ)ψ(s), where ψ≥0 is a nonzero smooth function compactly supported on the patch and χ=1 near 0 with small compact support. Then φ is a smooth compactly supported ambient test function, φ|∂D=0 and ∂νφ=ψ. Hence ⟨L_D,φ⟩=−∫|q_D|²ψ<0. Every neighborhood of every boundary point is detected, proving equality of supports. Possible isolated or complicated zero subsets of q_D do not remove boundary points from the support.

# proposition root:global-traction-family-recovery

## statement

For each original admissible D define

\[
B_D(\tau,\omega)=\int_{\partial D}
e^{\tau\omega\cdot x}(\omega\cdot\nu)|q_D|^2\,dS,
\quad \tau>0,\quad\omega\in S^2.
\tag{R8}
\]

If two such obstacles have identical B_D for all these parameters, then D_1=D_2. This proposition does not claim that (R8) is given by the original measurements.

## proof

The compact support of L_D makes H_D(z)=⟨L_D,e^(z·x)⟩ entire on C³: the exponential power series and its finite number of derivatives converge uniformly on compact x,z sets. At z=τω,

\[
H_D(\tau\omega)=-\tau B_D(\tau,\omega).
\]

Equality of B therefore gives equality of H on R³\{0}, and at 0 by continuity. Fixing two coordinates real and applying the one-variable identity theorem in the third, then repeating in the other coordinates, proves equality on C³. In particular the Fourier transforms of the two distributions agree on real frequencies.

Here is the needed injectivity in this particular setting. L=L_1−L_2 is the divergence of a compact finite vector measure and has order at most one. For φ∈C_c^∞(R³), Fourier inversion gives φ(x)=(2π)⁻³∫exp(iξ·x)φ̂(ξ)dξ. The integral and its first derivatives converge absolutely and uniformly on the compact support of L because φ̂ decays faster than every polynomial. Thus the distribution may act under the integral. If ⟨L,exp(iξ·x)⟩=0 for all ξ, then ⟨L,φ⟩=0 for all φ. Hence L_1=L_2.

The traction-support lemma yields ∂D_1=∂D_2=S. In R³\S, each exterior G_j is both open and relatively closed: its boundary is S, using the original one-sided smooth boundary. It is connected, contains all sufficiently distant points, and is therefore precisely the unbounded component of R³\S. Thus G_1=G_2, so closure(D_1)=closure(D_2). A smooth one-sided open obstacle is regular open, D_j=int closure(D_j); hence D_1=D_2. This also covers disconnected obstacles and boundaries. If either is empty, the empty-support conclusion forces the other boundary empty; boundedness then forces that obstacle empty as well.

# Original-target attempt: extracting the traction family from one far field

The preceding proposition would finish alternative A if the original equality F_1=F_2 implied equality of every B in (R8). Unlike a conditional statement with an added geometric hypothesis, it identifies a precise information-recovery step still required from the original measurements. The family B is not substituted for those measurements.

The unweighted stress derivation and the full weighted subtraction are given in the accompanying complete stress proof, incorporated into PROOF.md. Define V_j=U_j in G_j and zero in closure(D_j). For a hypothetical equal-data pair, differences of the following integrands have compact support. The exact identity is

\[
B_{D_1}(\tau,\omega)-B_{D_2}(\tau,\omega)
=-2\tau\int_{\mathbb R^3}
\left\{\left|\partial_\omega(e^{\tau\omega\cdot x/2}V_1)\right|^2
-\left|\partial_\omega(e^{\tau\omega\cdot x/2}V_2)\right|^2\right\}dx.
\tag{R9}
\]

The braces mean a pointwise difference before integration. This is valid in the full original class through the separate smooth original boundaries, with no smooth-mismatch assertion. Equality of the far fields cancels the outer terms, but does not establish that the right-hand side is zero.

We tested the suggested central shortcut 'equal outer fields plus Helmholtz and zero walls make that compact bulk term vanish' by taking a nonzero Dirichlet eigenfunction in a ball, zero-extending it, and comparing it with zero. The outer germs agree exactly. Yet the exponential stress equals 4π(s cosh s−sinh s)/s²>0, s=τπ/k. This is an exact countermodel to the reduced cancellation step. Its exterior field is zero, so it does not satisfy the coefficient-one plane-wave condition and is explicitly not an original counterexample. The helper also gives a smooth complex ball eigenfunction with nonconstant phase, ruling out a repair based merely on excluding constant-phase cavity fields.

A direct attempt to construct a radiation-preserving weighted adjoint also fails at an explicit equation. For a constant complex vector ζ and any Helmholtz solution W,

\[
(\Delta+k^2)(e^{\zeta\cdot x}W)
=e^{\zeta\cdot x}\{2\zeta\cdot\nabla W+(\zeta\cdot\zeta)W\}.
\tag{R10}
\]

Even when ζ·ζ=0 and ζ·d=0 so the incident part of W=bar U has zero error, its scattered part leaves 2e^(ζ·x)ζ·∇bar s. This is not an outgoing homogeneous solution supplied by the original data. Removing it requires a further PDE construction whose boundary values are not fixed by the one measured field. It cannot be silently replaced by the response to new complex incident waves or by a full Dirichlet-to-Neumann operator. No small-error or high-τ argument has been established: the error in (R10) grows with ζ.

Finally, retaining just singularity locations was already refuted by the two physical balls. Retaining a complete germ avoids that counterexample, but analytically continuing an exterior layer expression is not the same as using the literal interior layer integral. The primary-paper audit in SOURCES.md locates this precise obstruction in Ramm's equation-(4) continuation. No retrieved complete proof repairs (R9) or constructs a physical violation of the original statement.

The first open arrow for the final route is therefore exactly

\[
F_{D_1}=F_{D_2}\text{ for the original fixed }k,d
\quad\Longrightarrow\quad
B_{D_1}(\tau,\omega)=B_{D_2}(\tau,\omega)
\text{ for every }\tau>0,\omega\in S^2.
\tag{OPEN}
\]

All original smooth obstacles, including nonnested pairs and possibly disconnected common exterior, remain within this unresolved arrow. It has not been verified or disproved. The sufficiency of its conclusion is a global scoped result, not the original endpoint.


# theorem thm:original-target-unresolved

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No complete proof of alternative A and no exact construction for alternative B has been established. The precise first open arrow is equal original full complex far fields ⇒ equality of B_D(τ,ω) for every τ>0 and ω∈S². The global traction-family proposition proves the sufficiency of that conclusion, but (R9) retains an uncontrolled signed bulk difference. All preceding exact results are scoped author derivations and do not close this arrow.
