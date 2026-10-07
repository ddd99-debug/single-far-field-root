# Independent derivation for the infinite negative-phase baseline

Review scope: the entire new abstract operator construction, including its full distribution spaces and infinite angular spectra. The reviewer contributed to earlier M33/actual-load work and reviewed the preceding finite-rank baseline. This is an independent derivation and hostile read of the new baseline, not a claim of history-blindness. No numerical truncation, native verification result, or obstacle-realization theorem is a premise.

The original sound-soft obstacle uniqueness problem remains unresolved. All conclusions below concern the explicitly constructed abstract operators.

## 1. Full smoothing and the adjustment P

Use the real orthonormal harmonic basis, area 4π, and the Hermitian pairing linear in its first argument. Write a_l=exp(−l(l+1)) and A Y_lm=a_l Y_lm. A distribution has polynomially bounded coefficients. Thus every series below with a Gaussian coefficient converges absolutely after any fixed derivatives, including evaluation on distributions. The addition formula extends polynomially to the complex quadric. On each complex compact its fixed derivatives have a geometric bound in l; the Gaussian dominates it. This verifies the claimed entire angular kernel extension, not merely real smoothness.

H=exp(−iαA), α=1/10, is unitary and differs from I by an analytic smoothing kernel since |exp(−iαa_l)−1|≤αa_l. H^{-1}=H* has the same property, so H is an automorphism of distributions. The antiunitary J conjugates the scalar i and commutes with A, hence JHJ=H*.

For u_+=(H−I)δ_d, u_−=(H*−I)δ_{−d}, and φ_±=(1±t)/2, define C=u_+L_++u_−L_− and P=I+C. Direct computation gives J u_+=u_−, L_±J=conjugate(L_∓), and therefore PJ=JP. All these functions and functionals are invariant under axial rotations, so P also commutes with that rotation group. They satisfy Pδ_d=Hδ_d and Pδ_{−d}=H*δ_{−d} exactly.

The full infinite addition formula yields

    ||Aδ_e||² = (4π)^{-1} Σ_{l≥0}(2l+1)e^{−2l(l+1)} < 2/(4π).

Indeed e^{−2l(l+1)}≤e^{−4l}<16^{−l} for l≥1, and Σ(2l+1)16^{−l}=272/225<2. Also ||L_±||=sqrt(4π/3). Thus ||C||≤2α sqrt(2/3)<1/5, so ||P^{-1}||<5/4. No unresolved finite matrix invertibility is hidden here.

An L² inverse suffices to construct the distribution inverse. For v in E', set u=v−P_X^{-1}Cv. Then Pu=v. If Pu=0, u=−Cu is smooth and L² injectivity forces u=0. The correction P^{-1}−I has range in span{u_+,u_−}: from P h∈span{u_+,u_−} it follows h=P h−C h lies in that same span. Thus it is finite rank and analytic, including the adjoint and inverse-adjoint corrections. The argument proves all distributional invertibility claims used in the sequel.

The mismatch at the other pole is exact:

    Hδ_{−d}−Pδ_{−d}=−2i sin(αA)δ_{−d} ≠ 0.

Its constant harmonic coefficient alone is nonzero. This is not an inference from a finite angular approximation.

## 2. Positivity controls every distribution order

For real s=q−k set w=(x,y,1−t²+s,s), K_0=ε(1+s²)^{-1}Σ M_w A M_w with ε=1/100, and B=P^{−*}K_0P^{-1}. Each term is positive and self-adjoint. Since each weight has a definite antipodal parity, the two copies of its sign cancel under J. Hence JBJ=B. The sum xAx+yAy is invariant under axial rotations, as are the other terms; so K_0 and B preserve the azimuthal sectors.

The source's estimate Σ||w_j||∞²≤4(1+s²) is valid: (1+|s|)²≤2(1+s²). Consequently ||K_0||≤.04 and ||B||<.16. The stronger P bound would improve the latter to .0625, but is unnecessary.

For an arbitrary distribution g, harmonic truncations g_N converge to g in some H^{−r} and are uniformly bounded there. If T is smoothing, Tg_N→Tg in H^r, so ⟨Tg_N,g_N⟩→⟨Tg,g⟩. This supplies a precise joint-continuity justification for every distributional quadratic-form limit. In particular

    ⟨K_0g,g⟩ = ε/(1+s²) Σ_{j,l,m} a_l |(w_jg)_{lm}|².

If K_0g=0, every w_jg vanishes. For s≠0 the fourth equation gives g=0. For s=0, xg=yg=0 puts the support at the two poles. In the local coordinates x,y at each pole, multiplication by both coordinate functions kills every positive-order Dirac derivative and permits only the undifferentiated mass. These masses are also killed by 1−t². Therefore

    ker_E' K_0(k)=span_C{δ_d,δ_{−d}},
    ker_E' K_0(q)=0 for q≠k,
    ker_E' B(q)=P ker_E' K_0(q).

This is stronger than an L² calculation. Every nonzero member of P span{δ_d,δ_{−d}} retains at least one nonzero point mass and so is not L². Thus B has trivial L² kernel for every real q.

## 3. Exponentiation and its distribution inverse factor

Let E=exp(−iB). The exponential is unitary for real q. For n≥2 the kernel of B^n is bounded on each complex angular compact by the product of an analytic row bound, ||B||^{n−2}, and an analytic column bound. The factorial denominators yield normal convergence of the complete kernel series and all fixed derivatives. The same argument, with a local operator bound, works for complex q away from k±i. This establishes joint local frequency/angular analyticity of E−I without an unproved closure property for arbitrary analytic operators.

Define ψ(λ)=(e^{−iλ}−1)/λ, ψ(0)=−i. It has no zeros on [0,.16]. L² functional calculus therefore makes ψ(B) invertible, and ψ(B)=−iI+C_ψ with C_ψ smoothing. The general formula

    (aI+C)^{-1}v=v/a−(aI+C)_X^{-1}(Cv/a)

is valid on distributions when a≠0 and the operator is invertible on X. Direct substitution verifies existence. A distributional kernel vector is automatically smooth, hence zero by L² injectivity. Smooth regularity of the correction follows from a u=T u−C u; Sobolev continuity follows by combining this relation with the L² inverse estimate. There is no spectral theorem on E' in this argument.

It follows that ker_E'(E−I)=ker_E'B. Also sin B is positive on L², and sin B is smoothing. The truncation limit from Section 2 proves

    Im⟨(E−I)v,v⟩=−⟨sin B v,v⟩≤0

for every distribution v. Strictness is only needed on L², where ker B=0 and sin λ>0 on (0,.16] give it. No distribution-valued square root or square-root smoothing theorem is needed.

## 4. Optical identities, exact matching, and individual columns

With S_1=H², S_2=HEH and F_j=2π(S_j−I)/(iq), the unitarity, smoothing, and analyticity conclusions follow from the established complete kernels. J is anti-linear, so JEJ=E* and JS_jJ=S_j*. The extra conjugation of 1/i gives JF_jJ=F_j*, which is exactly f_j(ω,e)=f_j(−e,−ω). Multiplication of S_j*S_j and S_jS_j gives

    F_j−F_j*=i q F_j*F_j/(2π)=i q F_jF_j*/(2π).

Both identities are required to infer normality. Their diagonal kernels give Im f_j(e,e)=q/(4π)∫|f_j(ω,e)|². The factors and signs agree with the normalization used in the source.

The exact column equation is

    (S_2−S_1)δ_e=0 iff Hδ_e∈P ker K_0(q).

For q≠k this is impossible. At q=k, singular-support comparison first forces e=±d; comparison of the coefficients of the two distinct Dirac masses then fixes the possible linear combination, not just its support. The equality holds at d and fails at −d by the explicit sine term in Section 1. Thus the entire positive-frequency matching set is exactly {(k,d)}.

Every S_1−I column is nonzero because its degree-zero coefficient is nonzero. For S_2 suppose S_2δ_e=δ_e and put v=Hδ_e. Then (E−I)v=(H*−H)δ_e. Expansion of the legitimate smoothing quadratic form yields

    Im⟨(H*−H)δ_e,Hδ_e⟩
      = Σ_{l,m} sin(2αa_l)|Y_lm(e)|² > 0.

The sum is absolutely convergent by Gaussian decay and strictly positive already at l=0. This contradicts the nonpositive distributional form of E−I. In particular the proof does not insert a Dirac mass into an L² spectral inner product.

## 5. All individual eigenphases are strictly negative

S_1−I is L²-injective from its exact harmonic eigenvalues e^{−2iαa_l}−1, and all its principal eigenphases are −2αa_l∈[−.2,0).

For S_2, an identity eigenvector f≠0 would, with w=Hf, satisfy Ew=H^{−2}w. The imaginary quadratic form on the left is nonpositive, while that on the right is Σ sin(2αa_l)|w_lm|²>0. Thus the identity is not an L² eigenvalue.

To exclude positive phases, the bound ||S_2−I||<2α+.16=.36 implies every eigenvalue e^{iλ} has principal |λ|<.4. This follows from sin(.2)≥.2−.2³/6>.18. If λ≥0, the transformed eigenvector equation is Ew=e^{iλ}H^{−2}w. Its right imaginary quadratic form is Σ sin(λ+2αa_l)|w_lm|²>0, because each angle is in (0,.6). Again it contradicts the nonpositive left side. Therefore every eigenphase of S_2 is in (−.4,0).

This argument does not pretend that phases of a product are sums of phases of its noncommuting factors. It uses the transformed eigenvector equation, which is exact.

S_j−I is compact normal and injective, so its eigenvectors form a complete orthonormal basis. For an associated phase λ<0 the real part of the corresponding F_j eigenvalue is (2π/q)sin λ<0. Expanding an arbitrary nonzero L² vector gives Re⟨F_jg,g⟩<0. This is strict negativity, not a uniform coercive lower bound; phases accumulate at zero. Injectivity plus normality gives dense range, and injectivity on an infinite-dimensional space excludes finite rank.

## 6. Joint complex rank three and local norm separation

Near d use e(u,v)=(u,v,sqrt(1−u²−v²)). Let δ'_z be the parameter derivative for a complex tangent vector z. It is a nonzero first-order singular distribution for z≠0. It lies in the sum of azimuthal m=±1 sectors. Since L_± vanish there and u_± are axisymmetric, P and P^{-1} act identically on these sectors. H commutes with rotations, hence

    g(d)=δ_d,  D_e g(d)[z]=Hδ'_z,
    g(e)=P^{-1}Hδ_e.

For Y(q,e)=P^{−*}K_0(q)g(e), Y(k,d)=0. Differentiating the full kernel gives the nonzero m=0 vector

    ∂_qY(k,d)=εP^{−*}[(1−t²)Aδ_d].

All input weights vanish at the base, so only the derivative of w_3 at the input with the nonzero output multiplier survives. Analyticity and the nonzero constant coefficient of Aδ_d ensure this vector is nonzero.

The tangent derivative is P^{−*}K_0(k)Hδ'_z and lies in m=±1. If it vanished then Hδ'_z would be in span{δ_d,δ_{−d}}. But Hδ'_z=δ'_z plus an analytic function; its first-order singularity cannot be canceled by undifferentiated point masses. Therefore z=0. This proves complex tangent rank two, and the disjoint m sectors prove full complex rank three.

The derivative of the actual column difference is obtained by multiplying DY by Hψ(B(k)) and the nonzero scalar 2π/(ik). All are injective on the relevant distributions. Derivatives of these factors do not contribute because Y(k,d)=0. This proves the rank claim for the completed column, not an intermediate kernel alone.

For each fixed C^m norm the injective real three-parameter derivative has a positive minimum on its compact unit sphere. The full analytic kernel gives an o(parameter distance) remainder in that same C^m norm. Shrinking the neighborhood yields the claimed local linear lower bound for ||f_2(·,e;q)−f_1(·,e;q)||_{C^m}. No common neighborhood for all m and no uniformity over arbitrary k are required. One must not claim that e↦δ_e is real analytic in E'; only its derivatives and the analyticity of the smoothed column are used.

## 7. Difference kernel and exact limitation

At q=k the complete distribution kernel is H^{-1}P span_C{δ_d,δ_{−d}}, and away from k it is zero. It contains δ_d. Since H^{-1}P is I plus analytic smoothing, every nonzero element of the two-dimensional space still has a nonzero point-mass singularity, so the L² difference is injective even at the matching frequency. Reciprocity gives adjoint injectivity and hence dense range. The difference need not be normal, and no normality of it is used.

These calculations verify all six stated abstract operator properties with the full infinite angular spectrum. They do not construct any physical obstacle, an exterior Helmholtz field, a full zero Dirichlet trace, or the frequency analyticity of a physical resolvent. In particular strict negative real quadratic forms and joint rank three do not, by themselves together with the other listed identities, exclude isolated equality of two full plane columns. This remains a test of insufficient operator hypotheses, not a counterexample to the original uniqueness problem.

## 8. Precise scope of this independent check

The proof and statement were read completely. The contextual Colton normalization had already been checked against the cited primary pages during the v1 audit, and is independently rederived here. This v2 review does not claim a new full-paper source read and does not require any literature result as an unproved construction premise. The reviewer made no native request, numerical angular truncation, Git/GitHub action, publication action, or change to the author files or frozen v1 review.

Two wording suggestions were sent before author freeze: replace the phrase about complex frequency “poles” by “possible singularities” (exponentiation need not preserve meromorphic pole type), and explicitly name the column-difference norm in statement item 5. Neither changes the operator definition or any estimate above. Final author-version binding and disposition are recorded separately in AUDIT.md.
