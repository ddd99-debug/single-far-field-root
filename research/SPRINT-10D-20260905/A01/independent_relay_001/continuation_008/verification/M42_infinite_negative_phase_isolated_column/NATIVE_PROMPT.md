Run_id: 20260908T215107Z_1fa7b0dd084e. Statement: # Exact abstract isolated-column model with an infinite negative-phase baseline

For every fixed k>0 and d∈S² there exist two families S_j(q), q>0, on L²(S²,dσ), with area4π, satisfying all the following properties. Write F_j(q)=2π(S_j(q)−I)/(iq) and f_j(ω,e;q) for its full kernel.

1. S_j(q) are unitary, and S_j−I have jointly real-analytic kernels in both angular variables and q. Each angular kernel extends holomorphically to the product of the complex quadrics z·z=1. Frequency analyticity here is local near every real q>0; no entire-frequency or upper-half-plane analyticity is asserted.
2. With Jg(ω)=overline(g(−ω)), JS_jJ=S_j*, so f_j(ω,e;q)=f_j(−e,−ω;q). Exactly F_j−F_j*=iq F_j*F_j/(2π)=iq F_jF_j*/(2π). In particular Im f_j(e,e;q)=q/(4π)∫|f_j(ω,e;q)|²dσ(ω).
3. Every F_j(q) is compact, normal, injective with dense range and infinite rank. Re⟨F_j(q)g,g⟩<0 for every nonzero g∈L². Every individual plane column f_j(·,e;q) is nonzero.
4. The full matching set is exactly {(q,e):q>0,e∈S²,f_1(·,e;q)=f_2(·,e;q)}={(k,d)}. The common column is nonzero. No finite angular truncation is involved.
5. At (k,d), the derivative of (q,e)↦f_2(·,e;q)−f_1(·,e;q), with its two incident tangent coordinates, has complex-linear rank3. For each nonnegative integer m there are c_m,δ_m>0 such that the C^m norm of f_2(·,e;q)−f_1(·,e;q) is at least c_m(|q−k|+|e−d|) whenever |q−k|+|e−d|<δ_m.
6. F_2(q)−F_1(q) is injective on L² with dense range at every q>0. On distributions its kernel is zero for q≠k and a precisely specified two-dimensional space at q=k, containing δ_d and no nonzero L² vector.

This is an abstract operator existence theorem. It supplies no obstacles, exterior Helmholtz solutions, outgoing scattered fields, full Dirichlet boundary traces, local scattering realization or physical counterexample. These properties show that the listed analytic, reciprocal, unitary, phase and parameter-separation conditions alone do not prohibit an isolated equal plane column. They do not settle the original obstacle uniqueness Goal.
. Proof:
# Infinite-rank reciprocal-unitary model with an isolated matching plane column

This is a self-contained new version, with a different baseline from the frozen positive-phase finite-rank construction. The previous construction and its independent review remain unchanged. Throughout, operators are abstract operators on the sphere. No inverse-scattering realization is assumed.

## 1. Harmonics, distributions and an analytic positive kernel

Let the Hilbert space be X=L²(S²,dσ), with area4π and inner product linear in its first argument. Fix an orthonormal Cartesian frame (x,y,t) on the sphere with t=ω·d. Let Y_lm be a real orthonormal spherical-harmonic basis. Its degree-l projector has kernel (2l+1)P_l(ω·η)/(4π). Define

    a_l=exp(−l(l+1)),       A Y_lm=a_l Y_lm,
    (Jg)(ω)=overline(g(−ω)).

A is positive, self-adjoint, injective, has norm1 and commutes with the antiunitary involution J and all rotations. Its kernel is real and symmetric. It maps distributions to smooth functions: harmonic coefficients of a distribution grow at most polynomially, whereas a_l decreases faster than a Gaussian in l.

All kernels called analytic below have actual full series, not finite-mode approximations. On each compact subset of the complex quadric product, the polynomials P_l(z·w), together with every fixed derivative, grow at most C^l times a polynomial in l. The Gaussian a_l therefore makes the addition-formula series normally convergent. A has a jointly holomorphic kernel on that product. The same reasoning applies to diagonal coefficients bounded by C a_l, to polynomial multipliers, and to finite-rank analytic kernels.

For a distribution g the Hermitian pairing is exactly

    ⟨Ag,g⟩=Σ_lm a_l |g_lm|².                         (1.1)

It is absolutely convergent. Truncating g in harmonics justifies the identity: the first argument converges in C∞ and the second in distributions. Every term is nonnegative; equality to zero implies g=0. This also justifies sums of forms ⟨A(wg),wg⟩ for smooth polynomial multipliers w. Whenever a positive smoothing operator T is used later, its quadratic form on distributions is nonnegative by precisely this truncation argument: T g_N→Tg in C∞, g_N→g in distributions, and the g_N are bounded in a fixed negative Sobolev space.

## 2. Infinite analytic baseline and its reciprocal adjustment

Set α=1/10 and

    H=exp(−iαA).

It is unitary, invertible on distributions, commutes with rotations, and JHJ=H*. The diagonal coefficients of H−I and H*−I have modulus at most α a_l, so these operators have the analytic kernels proved in Section1. All their powers and inverses used here have the same property.

Write δ_+=δ_d, δ_−=δ_−d, and put

    u_+=(H−I)δ_+,      u_−=J u_+=(H*−I)δ_−,
    φ_±(ω)=(1±t)/2,   L_±g=∫φ_± g,
    P=I+u_+ L_+ +u_− L_−.                           (2.1)

The linear integrals mean distribution evaluations when needed. The functions u_± are analytic and invariant under rotations about d. The identities L_+(Jg)=overline(L_−g) and L_−(Jg)=overline(L_+g) give PJ=JP. P also commutes with rotations about d.

Here is a quantitative invertibility bound. The addition formula gives

    ||Aδ_e||²=Σ_l (2l+1)exp(−2l(l+1))/(4π)<2/(4π).

Indeed for l≥1, exp(−2l(l+1))≤exp(−4l)<16^(−l), since e>2, and Σ_l≥0(2l+1)16^(−l)=272/225<2. Therefore ||u_±||≤α√(2/(4π)), while ||L_±||=√(4π/3). Consequently

    ||P−I||≤2α√(2/3)<1/5,      ||P⁻¹||<5/4<2.      (2.2)

This first proves invertibility on X. It also proves distributional invertibility, without an operator norm on distributions: write P=I+C with C a finite-rank analytic smoothing operator. For a distribution v define u=v−P⁻¹Cv using the X inverse on the smooth Cv. The correction is smooth, since if Ph is smooth then h=Ph−Ch is smooth. Substitution yields Pu=v; a distribution in ker P is smooth and then vanishes by X injectivity. P⁻¹−I=−P⁻¹C is finite-rank analytic: its range lies in the analytic span of u_±. The same applies to P*, P^{−*}. Thus every formula below acts on all distributions. Taking adjoints of PJ=JP shows that P*, P⁻¹, P^{−*} also commute with J.

At the poles, (2.1) gives

    Pδ_+=Hδ_+,          Pδ_−=H*δ_−.                (2.3)

The difference Hδ_−−Pδ_−=−2i sin(αA)δ_− is nonzero. For example, its degree-zero coefficient is −2i sinα times the nonzero constant coefficient of δ_−. The use of H* at the other pole is essential.

## 3. A positive operator with its full distribution nullspace

For real q let s=q−k and define

    w_1=x,  w_2=y,  w_3=1−t²+s,  w_4=s,
    K_0(q)=ε/(1+s²) Σ_(j=1)^4 M_wj A M_wj,  ε=1/100,
    B(q)=P^{−*}K_0(q)P⁻¹.                         (3.1)

For real q these operators are positive and self-adjoint. Each w_j has a definite antipodal parity, so K_0 commutes with J; the congruence and Section2 give JBJ=B. They commute with rotations about d: xAx+yAy is invariant under rotation of the first two axes, and the other terms are axisymmetric. Their full angular kernels are analytic. In complex q the formulas are holomorphic away from q=k±i. This is a local real-frequency assertion, with no claimed causal or upper-half-plane resolvent.

The elementary estimate

    Σ_j ||w_j||∞²≤2+2(1+s²)+s²≤4(1+s²)

and (2.2) give

    ||K_0||≤4ε,       0≤B,       ||B||<16ε=4/25.   (3.2)

For every distribution g, pairing K_0 g with g and using (1.1) shows that K_0g=0 implies w_jg=0 for all j. Conversely these four equations imply K_0g=0. If s≠0 the constant weight w_4 forces g=0. If s=0, xg=yg=0 first forces support at the two poles. In the local coordinates x,y at either pole, a distribution supported there is a finite sum of derivatives of a Dirac mass. The multiplication identities x∂_x^a∂_y^bδ=−a∂_x^(a−1)∂_y^bδ and the analogous y identity force every positive derivative coefficient to vanish. Thus only undifferentiated masses remain. Both are also killed by 1−t². We have proved

    ker_E' K_0(q)=0,                            q≠k,
    ker_E' K_0(k)=span_C{δ_+,δ_−},
    ker_E' B(q)=P ker_E' K_0(q).                (3.3)

In particular B is injective on X for every real q, since the last span has a nonzero Dirac singularity for every nonzero member. No distribution spectral theorem or finite-dimensional approximation is used here.

## 4. The exponential and extension of its invertible factor

Define E(q)=exp(−iB(q)). It is unitary for real q. The difference E−I has a full analytic smoothing kernel. For n≥2 express the kernel of B^n by its first analytic kernel row, the bounded operator B^{n−2}, and its last analytic kernel column. On any angular complex compact their absolute values and fixed derivatives are bounded by C²||B||^(n−2). The exponential factorial denominator makes the series normally convergent. The same estimate on compact complex q neighborhoods proves joint holomorphy there. The n=1 term was already established.

Let ψ(λ)=(exp(−iλ)−1)/λ, with ψ(0)=−i. Then

    E−I=ψ(B)B=Bψ(B).

The scalar ψ has no zero on [0,4/25]. Functional calculus on X therefore makes ψ(B) invertible there. Its difference from −iI is analytic smoothing by the same series argument. If T=aI+C, a≠0, is X-invertible with C smoothing, the formula

    T⁻¹v=v/a−T_X⁻¹(Cv/a)

defines its inverse on distributions. It is verified by direct substitution; if Tu=0 then u=−Cu/a is smooth and vanishes by X invertibility. The smoothness and Sobolev continuity of the correction follow from u=(Tu−Cu)/a. Applying this with a=−i gives

    ker_E'(E−I)=ker_E' B.                        (4.1)

For later signs, sin B is a positive smoothing operator, because its X spectrum is in [0,4/25] where sine is nonnegative. Distribution truncation as in Section1 consequently gives

    Im⟨(E−I)v,v⟩=−⟨sin B v,v⟩≤0                (4.2)

for every distribution v. It is strictly negative for nonzero v∈X: B has zero X kernel and sine has no further zero on its spectrum. This uses only the X spectral theorem followed, for the non-strict distribution assertion, by smoothing approximation.

## 5. Unitarity, full optical identities and local analyticity

Define for q>0

    S_1(q)=H²,       S_2(q)=H E(q) H,
    F_j(q)=2π(S_j(q)−I)/(iq).                     (5.1)

Products of bounded unitary operators make both S_j unitary. Their differences from I are analytic smoothing by Sections1–4; composition with H=I plus an analytic smoothing operator preserves the angular and local frequency kernel assertions. This can be checked by the same bounded middle-operator estimate used for exponentials.

JHJ=H*, and the antilinearity of J together with JBJ=B gives JEJ=E*. Thus JS_jJ=S_j*. With the normalization (5.1), antilinearity yields JF_jJ=F_j*. Writing this equality at the kernel level gives

    f_j(ω,e;q)=f_j(−e,−ω;q).

Multiplying S_j*S_j=I and S_jS_j*=I gives exactly

    F_j−F_j*=iq F_j*F_j/(2π)=iq F_jF_j*/(2π).    (5.2)

So F_j is compact and normal. All kernels here are smooth, hence evaluating the diagonal gives Im f_j(e,e;q)=q/(4π)∫|f_j(ω,e;q)|²dσ(ω). This equality is derived, not imposed only on a finite matrix.

For context, the normalization is that of D. Colton, Inverse Acoustic and Electromagnetic Scattering Theory, MSRI Publications47 (2003), Section3, printedpp80–83: reciprocity(3–1), far-field operator(3–3), Lemma3.3 and Theorem3.4 with(3–5),(3–6). Primary source https://library.slmath.org/books/Book47/files/colton.pdf ; paper_id=MSRI47/Colton2003; arXiv id=none identified. Those results state these properties for actual exterior sound-soft Helmholtz solutions, with scattered asymptotic exp(iqr)f/r. The source's Green-identity proof uses the full Dirichlet boundary. It supplies no converse realizing arbitrary operators with these identities as obstacles. No result of that paper is a black-box premise of this construction; the algebra above proves all identities used here directly.

## 6. Exactly one equal full column

For every real q>0 and every e∈S²,

    (S_2−S_1)δ_e=H(E−I)Hδ_e.

By (3.3),(4.1) it vanishes if and only if Hδ_e belongs to P ker K_0(q). When q≠k, invertibility of H excludes this. At q=k, all members of P span{δ_+,δ_−} have only the corresponding two possible point singularities and otherwise analytic corrections. Hence the equation forces e=+d or e=−d. Comparison of the two Dirac coefficients forces respectively Hδ_+=Pδ_+ or Hδ_−=Pδ_−. The first holds by(2.3); the second fails by the nonzero sin(αA)δ_− calculation. This proves the matching set exactly {(k,d)}.

The common column is (2π/(ik))(H²−I)δ_d. It is nonzero since its degree-zero coefficient is (2π/(ik))(exp(−2iα)−1)Y_00(d), which is nonzero. Every column of S_1−I is nonzero for the same reason.

To prove individual nonvanishing for S_2, suppose S_2δ_e=δ_e. Put v=Hδ_e. Then

    (E−I)v=(H*−H)δ_e.

The Hermitian pairing with v is legitimate because both first arguments are smoothing images. Expanding the right side in real harmonics gives

    Im⟨(H*−H)δ_e,Hδ_e⟩
       =Σ_lm sin(2αa_l)|Y_lm(e)|² >0.            (6.1)

The sum converges absolutely by Gaussian decay and is positive already in degree zero. Formula(4.2) says the left side is nonpositive, a contradiction. Thus every individual F_j column is nonzero, without treating Dirac masses as X vectors.

## 7. Individual injectivity, infinite rank and strict phase sign

S_1−I has eigenvalues exp(−2iαa_l)−1, all nonzero. It is injective on X and has infinite rank. The eigenphases of S_1 are −2αa_l∈[−1/5,0).

If S_2 f=f for nonzero f∈X, set w=Hf. The equation becomes E w=H^(−2)w. Its imaginary quadratic form on the left is nonpositive by(4.2), whereas the right has imaginary part

    Σ_lm sin(2αa_l)|w_lm|²>0,

a contradiction. Hence S_2−I is also X-injective. Being compact and normal, each F_j has dense range: normality gives ker F_j*=ker F_j=0. A finite-rank operator on the infinite-dimensional X cannot be injective, so both ranks are infinite.

We prove the claimed stronger negative real quadratic form rather than infer it just from unitarity. The norm estimate

    ||S_2−I||≤2||H−I||+||E−I||<2α+4/25=9/25

implies that any eigenvalue exp(iλ) of S_2 differing from1 has its principal angle |λ|<2/5. Indeed |exp(iλ)−1|=2|sin(λ/2)| and sin(1/5)≥1/5−(1/5)^3/6>9/50. If λ≥0 for an eigenvector f, putting w=Hf gives

    E w=exp(iλ)H^(−2)w.

The imaginary quadratic form of the right is Σ_lm sin(λ+2αa_l)|w_lm|²>0, since 0<λ+2αa_l<3/5<π. This contradicts the nonpositive left side. Thus every such eigenphase is strictly negative. The possibility of eigenvalue1 has just been excluded.

A compact normal operator admits an orthonormal basis of eigenvectors together with its kernel; here the kernel is zero. For an eigenphase λ∈(−2/5,0), the corresponding eigenvalue of F_2 is 2π(exp(iλ)−1)/(iq) and has real part (2π/q)sinλ<0. For F_1 the same computation uses λ=−2αa_l. Expanding any nonzero f in these respective complete bases and summing the bounded quadratic form proves

    Re⟨F_j f,f⟩<0.                              (7.1)

These are exact properties of the constructed operators. They are not being asserted as universal phase bounds for all physical obstacles.

## 8. The full joint derivative has rank three

Take local incident coordinates e(u,v)=(u,v,√(1−u²−v²)) near d and let δ'_z denote the derivative of δ_e for a tangent vector z=(u,v). These are parameter derivatives of distributions: their evaluation on a test function is its directional derivative at d. They have order one and a nonzero first-derivative singularity whenever z≠0, also for a nonzero complex tangent vector.

Set

    g(e)=P⁻¹Hδ_e,
    Y(q,e)=B(q)Hδ_e=P^{−*}K_0(q)g(e).

At the base, g(d)=δ_+ and Y(k,d)=0. The derivatives of φ_± at d in either tangent direction are zero. In fact L_± vanish on every azimuthal m=±1 distribution, while u_± are axisymmetric. Thus P and P⁻¹ act as the identity on those two azimuthal sectors. H commutes with all rotations, and δ'_z is in their sum; hence

    D_e g(d)[z]=Hδ'_z.                            (8.1)

Differentiation in q of the exact K_0 kernel at δ_+ gives

    ∂_qY(k,d)=εP^{−*}[(1−t²)Aδ_+].              (8.2)

Indeed all input weights w_j(d) vanish at s=0. Their q derivatives contribute only j=3 with nonzero output multiplier 1−t²; j=4 has zero output multiplier at the base. The prefactor derivative and derivatives of the other factors therefore contribute zero. The bracket in(8.2) is a nonzero axisymmetric analytic function: Aδ_+ has a nonzero constant coefficient and cannot vanish on the open set where 1−t²≠0 unless it vanishes identically.

The tangent derivative is

    D_eY(k,d)[z]=P^{−*}K_0(k)Hδ'_z.              (8.3)

Every operator displayed commutes with rotations about d, so this lies in the sum of azimuthal sectors m=±1, whereas(8.2) lies in m=0. It remains to show injectivity of(8.3) on the complex two-dimensional tangent space. If it vanished for some z, then Hδ'_z would belong to ker K_0(k)=span{δ_+,δ_−}. But Hδ'_z=δ'_z+(H−I)δ'_z, and the latter correction is analytic. Comparing first-order point singularities makes z=0. Thus(8.3) is complex-linearly injective. The disjoint azimuthal sectors and nonzero(8.2) now prove that DY has complex rank3.

The full kernel difference satisfies

    (S_2−S_1)δ_e=Hψ(B(q))Y(q,e).

Since Y is zero at the base, its derivative there is multiplied only by the fixed injective operators Hψ(B(k)); the derivative of that factor contributes zero. The normalization2π/(iq) similarly contributes only a nonzero fixed scalar at the zero. All three output derivatives therefore remain independent. These derivatives are of the smooth, indeed analytic, full kernels in every C^m topology; no claim that e↦δ_e is analytic as a distribution-valued map is needed.

For a fixed m, an injective linear map from the three-dimensional real parameter space to C^m has a positive minimum norm on the unit parameter sphere. The actual smooth kernel Taylor remainder is o(|q−k|+|u|+|v|) in C^m. In a sufficiently small neighborhood it is less than half that minimum times the parameter norm. The local coordinate distance is comparable with |e−d|. This yields precisely the stated constants c_m,δ_m and lower bound.

## 9. Distribution kernel versus L² range of the difference

Sections3–4 give exactly

    ker_E'(F_2(q)−F_1(q))=0,                           q≠k,
    ker_E'(F_2(k)−F_1(k))=H⁻¹P span_C{δ_+,δ_−}.       (9.1)

The second space has dimension two and contains δ_d by(2.3). Every nonzero member has a nonzero Dirac coefficient at at least one pole, since both H⁻¹ and P are I plus analytic smoothing and the two singular supports are disjoint. Thus it contains no nonzero L² function. This proves L² injectivity of the difference at all frequencies. Reciprocity gives (F_2−F_1)*=J(F_2−F_1)J, hence adjoint injectivity and dense range. It is unnecessary to assert normality of this difference.

## 10. Complete theorem and physical boundary

For every already fixed k>0,d∈S², (2.1),(3.1),(5.1) construct exact infinite-dimensional operator families with all six properties in INFINITE_BASELINE_STATEMENT_v2.md: unitary I-plus-analytic-smoothing kernels; the exact reciprocal and both optical identities; individual injectivity, dense infinite rank, strictly negative real quadratic forms and nonzero plane columns; exactly one matching full plane column at(k,d); complex joint derivative rank3 with each C^m local lower bound; and the complete distribution/L² distinction(9.1). All assertions have been proved for the entire constructed families, with no angular truncation or incidence-amplitude change.

The construction gives no geometric object in R³. In particular no two admissible obstacles, exterior local Helmholtz fields, global outgoing scattered parts, or zero trace on a whole obstacle boundary have been supplied. Real-frequency analyticity with possible complex singularities at k±i does not establish the frequency continuation properties of a physical resolvent. The theorem only falsifies the sufficiency of the explicitly listed operator conditions for excluding an isolated equal column. The original sound-soft obstacle uniqueness Goal remains UNRESOLVED.


# Fresh complete verification boundary

This is one complete self-contained abstract operator theorem, not a physical obstacle pair or original uniqueness proof. Independently check every one of the six stated properties and all infinite-series, distribution-extension, spectral-sign, normalization and joint-rank claims. No prior PASS or bounded reviewer opinion is a premise. The original full obstacle Goal remains unresolved. Return any actual gap or error; do not silently add physical realization or upper-half-plane analyticity.


Use AGENTS.md to verify the above proof for the statement.