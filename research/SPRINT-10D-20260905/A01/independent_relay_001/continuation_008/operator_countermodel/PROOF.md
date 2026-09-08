# An exact analytic reciprocal-unitary isolated-column model

The theorem is stated in STATEMENT.md and repeated at the end. Everything below concerns abstract operators on the sphere; none is declared to be the scattering operator of an obstacle. The proof uses full infinite operators, not finite angular truncations.

## 1. Conventions and the smoothing operator

Let H=L²(S²,dσ), where ∫dσ=4π. Inner products are linear in the first variable. Choose orthonormal Cartesian axes (x,y,t) with t=ω·d. Rotation of these axes will cover every prescribed d. Put c(ω)=1/(4π) and let P₀g=c∫g be the orthogonal projection onto constants. Integration of a distribution against the smooth functions 1,t is meaningful; every operator of the form I plus a smooth finite-rank kernel below extends to distributions.

Define the antiunitary involution

    (Jg)(ω)=overline(g(−ω)).

Take a real orthonormal spherical-harmonic basis Y_lm. Its degree-l projector has kernel (2l+1)P_l(ω·η)/(4π). Define the full positive operator

    A Y_lm = exp(−l(l+1))Y_lm.

It is bounded with norm1 and is injective. Its kernel is real, symmetric and invariant under (ω,η)↦(−ω,−η); hence AJ=JA. This assertion needs no pointwise positivity theorem.

Here are all smoothing and analyticity facts needed later. A distribution on the compact sphere has polynomially bounded harmonic coefficients. Therefore its image under A has coefficients decaying faster than exp(−l²/2), so A maps distributions continuously to smooth functions. The projector addition formula extends to complex points of the quadric z·z=1. On each compact subset of the product of these quadrics, the polynomials P_l(z·w) and their fixed derivatives grow at most C^l times a polynomial in l. The Gaussian coefficient makes the full kernel series and every derivative converge normally there. It thus has a jointly holomorphic extension, and in particular is jointly real analytic on the real spheres. Multiplication by the coordinate polynomials and composition with smooth finite-rank polynomial kernels preserve these properties.

For a distribution g the Hermitian pairing of Ag with g equals

    Σ_lm exp(−l(l+1)) |g_lm|².                 (1.1)

The series converges absolutely. One way to justify the equality is to truncate g in spherical harmonics, use the ordinary L² identity, and pass to the limit in distributions on one side and in smooth functions on the other. Positivity of every coefficient makes (1.1) zero exactly when g=0. The same argument permits arbitrary finite sums of polynomial multipliers on the two sides of A.

## 2. A reciprocal finite-rank adjustment

Fix θ=π/6, write a=cosθ=√3/2, b=sinθ=1/2, and z=exp(iθ)−1. Set

    H=I+zP₀,
    ℓ(g)=(a−1)∫g+i b∫t g,
    P=I+cℓ.

The operator H is unitary: it multiplies constants by exp(iθ) and fixes their orthogonal complement. JHJ=H*, and H²=I+(exp(2iθ)−1)P₀. Also ℓ(c)=a−1, so

    P c=a c,       P⁻¹=I−cℓ/a.               (2.1)

These formulas hold on every Sobolev space and on distributions. All changes to the identity are finite-rank operators with polynomial kernels. Since Jc=c and ℓ(Jg)=overline(ℓ(g)), one has PJ=JP. Its inverse, adjoint and inverse adjoint also commute with J; the adjoint commutation follows by applying the antiunitary isometry in the inner-product definition of the adjoint.

An explicit uniform norm bound will avoid spectral phase ambiguities. Cauchy–Schwarz gives

    ||cℓ||≤(1−a)+b/√3=1−1/√3<1/2.

Thus ||P⁻¹||<2. No smallness assertion about a finite numerical matrix is involved.

For the two poles δ_+=δ_d and δ_−=δ_−d,

    Pδ_+=δ_++z c=Hδ_+,
    Pδ_−=δ_−+overline(z)c=H*δ_−.             (2.2)

More generally, if e∈S² and t_e=e·d,

    Hδ_e−Pδ_e=i b(1−t_e)c.                  (2.3)

In particular Hδ_−−Pδ_−=2i b c≠0.

## 3. A complete positive kernel with prescribed distribution nullspace

For q real let s=q−k and choose the four real polynomial weights

    w₁=x,   w₂=y,   w₃=1−t²+s,   w₄=s.

They have antipodal parities odd, odd, even, even. Let ε=1/100 and write M_w for multiplication. Set

    K₀(q)=ε/(1+s²) Σ_{j=1}^4 M_wj A M_wj,
    K(q)=P^{−*}K₀(q)P⁻¹.                   (3.1)

For real q these operators are bounded, positive, self-adjoint, and commute with J. For K₀ this follows from the parity of each weight and the real antipodally invariant A. Congruence by P⁻¹, which commutes with J, gives the assertions for K. Their kernels have the full analytic extensions established in Section1. Their dependence on q is real analytic; indeed the formulas extend holomorphically away from q=k±i. Positivity and adjoint statements are asserted only for real q.

Since |x|,|y|≤1, |w₃|≤1+|s| and |w₄|=|s|,

    Σ_j ||w_j||∞²≤2+2(1+s²)+s²≤4(1+s²).

Consequently ||K₀(q)||≤4ε and

    0≤K(q),    ||K(q)||<16ε=4/25<1          (3.2)

for every real q.

The distribution nullspace is exact. If K₀(q)g=0, pair with g and use (1.1) to obtain

    0=ε/(1+s²) Σ_j Σ_lm exp(−l(l+1)) |(w_jg)_lm|².

All terms are nonnegative; hence w_jg=0 for every j. Conversely those equations imply K₀(q)g=0. If s≠0, w₄=s forces g=0. If s=0, xg=yg=0 forces support(g)⊂{d,−d}: away from the poles at least one coordinate is invertible. Near a pole, x,y are local coordinates. A distribution supported at a point is a finite combination of derivatives of its Dirac mass; multiplying by x and y shows successively that every positive derivative coefficient is zero. Thus only the undifferentiated Dirac mass remains at each pole. Both masses are also killed by 1−t². It follows that

    ker_E' K₀(q)=0                       if q≠k,
    ker_E' K₀(k)=span_C{δ_+,δ_−}.         (3.3)

Since P and P* are invertible on distributions,

    ker_E' K(q)=P ker_E' K₀(q).           (3.4)

These computations control all distribution orders, not only measures or L² densities.

## 4. The exponential and its distribution kernel

Let E(q)=exp(iK(q)), defined by the norm-convergent exponential series on H. It is unitary. The difference E−I is analytic smoothing, not just compact. For clarity, write n≥2 terms of the kernel K^n as a first analytic kernel row, a bounded L² operator K^{n−2}, and a last analytic kernel column. On every complex angular compact their absolute values and fixed derivatives are bounded by C_K²||K||^{n−2}. Dividing by n! and summing gives normal convergence for the kernel series of E−I. On compact complex q neighborhoods the same estimate uses a local operator-norm bound, so dependence on q is holomorphic there. The n=1 term is already analytic. This proves every smooth and analytic claim for the full exponential.

We will not use a spectral theorem on a distribution space. Instead define the entire scalar function

    φ(λ)=(exp(iλ)−1)/λ,   φ(0)=i.

Then E−I=φ(K)K=Kφ(K), and φ(K)−iI is smoothing by the same series argument. By (3.2), φ has no zero on the L² spectrum of K, so φ(K) is invertible on H. Its inverse extends to every Sobolev space and distributions: write φ(K)=iI+C with C smoothing. Given any distribution v, define

    u=v/i−φ(K)⁻¹(Cv/i).

Here Cv is smooth and the second inverse is the L² inverse. This second term is smooth: if φ(K)h is smooth, then ih=φ(K)h−Ch is smooth. Direct substitution shows φ(K)u=v. If φ(K)u=0, then u=−Cu/i is smooth and L² invertibility gives u=0. These facts also prove continuity on each Sobolev space, using the bounded smoothing maps and the L² inverse.

Therefore

    ker_E'(E(q)−I)=ker_E' K(q).            (4.1)

This step is what permits exact plane columns without identifying Dirac masses with L² vectors.

## 5. Unitarity, reciprocity and normalized far-field kernels

Define

    S₁(q)=H²,     S₂(q)=H E(q) H,
    F_j(q)=2π(S_j(q)−I)/(iq),   q>0.       (5.1)

Both S_j are unitary and differ from I by jointly analytic smoothing kernels. Their positive-real-frequency analyticity follows from the already proved q analyticity; no entire-frequency extension is asserted.

Since JKJ=K and J is antilinear, JEJ=E*. Combined with JHJ=H* this gives JS_jJ=S_j*. If S=I+i q F/(2π), antilinearity converts this to JFJ=F*. At the kernel level it says

    overline(f(−ω,−e))=overline(f(e,ω)),

which is exactly f(ω,e)=f(−e,−ω). Unitarity on both sides of S gives by multiplication

    F−F*=i q F*F/(2π)=i q FF*/(2π).        (5.2)

Thus F is compact and normal. These operator equalities are equalities of smooth kernels. Taking a diagonal kernel value in the first equality proves the optical formula in the statement. This is an algebraic consequence for these abstract families, not an application of an obstacle realization theorem.

The physical normalization and the distinction from physical sufficiency were checked against D. Colton, Inverse Acoustic and Electromagnetic Scattering Theory, MSRI Publications47 (2003), Section3: equations(3–1),(3–3),(3–5),(3–6), Lemma3.3 and Theorem3.4, printedpp80–83. Primary source: https://library.slmath.org/books/Book47/files/colton.pdf ; paper_id=MSRI47/Colton2003; arXiv id=none identified. In the source these are properties of the sound-soft exterior Helmholtz solution with the exp(iqr)/r far-field convention. Its proof uses the whole Dirichlet trace in Green pairings. It does not prove that an arbitrary operator with these properties has such a realization. No result from that source is used as a black-box premise in the construction above.

## 6. Exactly one matching column and no zero individual columns

For every incident direction e, the distributional identity gives

    (S₂−S₁)δ_e=H(E−I)Hδ_e.

By (4.1) this vanishes exactly when Hδ_e∈ker K(q). If q≠k that kernel is zero, while H is invertible, so there is no match. At q=k, equations(3.3)–(3.4) say Hδ_e must be a combination of Pδ_+,Pδ_−. Singular supports force e to be one of the two poles, since all the corrections to Dirac masses in this formula are smooth.

For e=d, (2.2) gives a match. For e=−d, comparison of the two independent Dirac coefficients forces the candidate combination to be Pδ_− itself; equation(2.3) then disproves equality. This proves the entire matching set exactly as claimed. The common normalized column is

    f₁(ω,d;k)=f₂(ω,d;k)=(exp(2iθ)−1)/(2ik),

a nonzero constant in ω.

It is also useful to check the individual nonvanishing assertion rather than assume it from the common column. S₁−I has a nonzero constant column at every e. Suppose (S₂−I)δ_e=0. Set v=Hδ_e, a distribution. Then Ev=H*δ_e, so

    (E−I)v=(H*−H)δ_e=−2i b c.             (6.1)

The real part of the distributional Hermitian quadratic form of E−I is nonpositive, because

    Re⟨(E−I)v,v⟩=−1/2 ||(E−I)v||²≤0.     (6.2)

To justify this identity for v∈E', use the smoothing identity E+E*−2I=−(E−I)*(E−I): both sides are smoothing, so pairing extends by distribution convergence of smooth truncations; the right side converges in L². Inserting v=δ_e+z c into (6.1) gives the left side of (6.2) as

    Re[−2i b⟨c,δ_e+z c⟩]
      =Re[−2i b(1+overline(z))/(4π)]
      =−2b²/(4π),

which is compatible, not contradictory. Thus this energy computation alone is not a nonvanishing proof; the stronger spectral bound is needed.

Here is that proof. Equation(6.1) and invertibility of φ(K) imply

    Kv=φ(K)⁻¹(−2i b c).

This identity alone also does not exclude a solution. We instead use the spectral sector of E: for every distribution v,

    Im⟨(E−I)v,v⟩=⟨sin(K)v,v⟩≥0,          (6.3)

because K≥0 and its spectrum is contained in [0,4/25]. For distributions, write sin(K)=K^{1/2} sinc(K) K^{1/2}. Alternatively expand sin(K)=K T(K) with T≥cos(4/25)>0 and use the same positive smoothing quadratic-form limit; boundedness of the weighted quadratic forms follows from smoothness of sin(K) and K. Positivity persists under distributional smoothing approximations. For v=δ_e+z c, however, (6.1) gives

    Im⟨−2i b c,δ_e+z c⟩=−2ab/(4π)<0.

This contradicts (6.3). Hence S₂ has no identity plane column, proving every F₂ column nonzero. The failed use of only the real energy identity is deliberately shown, so it cannot be silently promoted to a proof.

## 7. Joint derivative and quantitative local separation

Use coordinates e(u,v)=(u,v,√(1−u²−v²)) near d and let g(e)=P⁻¹Hδ_e. Equation(2.3) gives

    g(e)=δ_e+i b(1−t_e)P⁻¹c.

The correction has zero first derivative at d. Therefore g(d)=δ_+, and its tangent derivatives are those of δ_e. The exact null identity along the base is K₀(k)δ_+=0.

Consider the smooth function into every C^m space

    Y(q,e)=K(q)Hδ_e=P^{−*}K₀(q)g(e).

At (k,d), differentiation of the complete kernel in the incident variable gives

    D Y(σ,u,v)=ε P^{−*}([(1−t²)σ+x u+y v] Aδ_+).     (7.1)

Indeed in K₀'s kernel each term is w_j(ω) A(ω,e) w_j(e). At the base all w_j(e) vanish, so derivatives of the kernel A and the scalar prefactor contribute zero. The derivative of w₃(e) in q is1 and its base output multiplier is1−t²; w₄ has base output zero. The derivatives in the incident tangent coordinates select w₁,w₂, while w₃ has zero tangent derivative at the pole. Equation(7.1) keeps all output factors and needs no asymptotic expansion.

The three functions (1−t²)Aδ_+,xAδ_+,yAδ_+ are complex-linearly independent. The analytic function Aδ_+ is not identically zero (its constant harmonic coefficient is nonzero), hence is nonzero on some open subset. A polynomial combination vanishing after multiplication must vanish there and therefore on the whole sphere by real analyticity. Evaluation at (x,y,t)=(±1,0,0),(0,±1,0) then forces all three coefficients to be zero. Thus (7.1) is injective, also after complexification.

Since

    (S₂−S₁)δ_e=H φ(K(q))Y(q,e)

and Y(k,d)=0, its first derivative is H φ(K(k))D Y. Both fixed operators are injective on distributions and preserve smoothness. The factor 2π/(iq) relating this expression to F₂−F₁ has no derivative contribution at the zero base and is nonzero. The full derivative asserted in the statement is therefore injective.

For each fixed m, this derivative is a linear injective map from a finite-dimensional space to C^m. Its norm on the unit sphere of parameters has a positive minimum. Smoothness of the complete kernels gives a Taylor remainder o(|σ|+|u|+|v|) in C^m, so after shrinking the neighborhood, at least half that minimum remains as a lower bound. The local spherical coordinate distance and |e−d| are comparable there. This yields c_m,δ_m and proves every claimed local estimate. No uniform constants over arbitrary k or geometry are asserted.

## 8. The L² and distribution kernels of the difference

At q≠k, (4.1) makes the distribution kernel of S₂−S₁ zero. At q=k, it equals

    H⁻¹P span_C{δ_+,δ_−}.                  (8.1)

This space has complex dimension2 and contains δ_+. Every nonzero vector in it has a nonzero Dirac coefficient at at least one pole, because all H⁻¹ and P corrections are smooth and the two singular masses are independent. Consequently none is in L². Thus S₂−S₁, and therefore F₂−F₁, is injective on L² even at k.

Reciprocity gives (F₂−F₁)*=J(F₂−F₁)J. Its adjoint is consequently injective too. The orthogonal complement of the range is the adjoint kernel, so the range is dense. This explicitly distinguishes L² injectivity from the distributional plane-column condition.

## 9. Full theorem and physical boundary

For every k>0,d∈S² the constructions (1.1)–(5.1), in any Cartesian frame with third axis d, produce two real-frequency analytic unitary I-plus-analytic-smoothing families. Their normalized kernels are reciprocal and satisfy both exact optical identities. Their only equal full plane column at positive frequency is at (k,d); that common column and every individual column are nonzero. Their joint three-parameter derivative there is complex-linearly injective and gives all fixed C^m local linear lower bounds. The L² difference is injective with dense range at all positive frequencies, while its distribution kernel at k is exactly the two-dimensional space (8.1).

Changing the choice of the first two frame axes conjugates the auxiliary construction and does not affect existence for the prescribed d. There is no rescaling of incident amplitude and no hidden finite-mode approximation. The operators, however, have not been realized by an exterior Helmholtz solution on any obstacle. In particular no full Dirichlet trace, outgoing scattered field, local scatterer, or pair of admissible obstacles is supplied. Nor does real-frequency analyticity assert upper-half-plane resolvent analyticity. These missing physical properties are not hypotheses silently discharged by the operator algebra. The original Goal remains unresolved.
