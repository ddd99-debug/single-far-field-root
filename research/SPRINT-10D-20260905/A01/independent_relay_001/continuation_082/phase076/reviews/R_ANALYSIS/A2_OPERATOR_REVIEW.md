# Independent nonauthor review: A2 complete singular-kernel construction

Terminal verdict: CHECKPOINT.

## Exact object and review scope

Reviewed phase_076/tasks/A2/PROOF.md, 21456 bytes, SHA256 c66c806dbeec896b4c7f35aea59abee02709b55d99b7b0e5f8cd10f72304e975. The exact snapshot is A2_PROOF_REVIEWED.md in this directory. The requested carrying object is Section 5, including its positivity identity, distributional nullspace, analytic exponential kernel, reciprocity and optical identity. The surrounding physical discussion was read to check scope and normalization; this report does not purport to independently certify every separate statement in Sections 1–4.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; configured gpt-6-astra/ultra; effective backend unverified. This reviewer did not author A2's construction. No service submission, nested role or author-file edit was made.

## Assessment

No critical mathematical error or unproved implication was found in Section 5's exact **abstract operator** statement. The construction does give a reciprocal unitary S on L2(S2) with S-I analytic smoothing, complete distributional kernel span{delta_d,delta_-d}, and zero L2 kernel. It therefore refutes the stated abstract regularity shortcut even when the complete generalized kernel is finite-dimensional.

It supplies no physical sound-soft scatterer or equal-data obstacle pair. Its annihilation of a pure plane channel actually prevents identification with the far-field operator of any nonempty sound-soft obstacle. That limitation is explicitly stated by A2 and is necessary.

## 1. Distributional positivity is legitimate

Choose a complete real orthonormal spherical-harmonic basis Y_lm. If v is a distribution on the compact sphere, its coefficients have polynomial growth (equivalently v belongs to some negative Sobolev space). Thus

    sum_lm exp(-l(l+1)) |v_lm|²

converges absolutely, and is exactly the pairing of the smooth function Tv with the conjugate distribution. This is a smooth/distribution dual pairing, not an undefined product of two distributions. It equals ||T^(1/2)v||²_L2.

Since f_j are real, transposition of their multiplication operators gives

    <Au,conjugate(u)>=(1/10) sum_j ||T^(1/2)(f_j u)||².

Finite harmonic approximation is justified by the same polynomial versus Gaussian bounds. If Au=0, each nonnegative term is zero, and the nonzero heat multipliers force every harmonic coefficient of f_j u to be zero. Conversely both multipliers annihilating u makes Au=0. Hence ker A on distributions is exactly the common multiplier kernel.

## 2. The common multiplier kernel contains only the two point masses

The simultaneous zero set of f1,f2 is exactly {d,-d}. A distribution killed by both is supported there, by multiplying locally by the reciprocal of a nonvanishing f_j away from that set. Near each pole (f1,f2) are valid smooth coordinates because e1,e2 span the tangent plane. A point-supported distribution is a finite sum of derivatives of delta. Multiplication by a coordinate gives

    x_j partial^alpha delta = -alpha_j partial^(alpha-e_j)delta.

The equations for j=1,2 eliminate every positive-order derivative coefficient. The remaining constants times delta are annihilated by both f_j. Thus the claimed distributional kernel is exactly two-dimensional, with no unexamined derivative-of-delta channels.

## 3. Exponentiation neither loses nor adds generalized fixed vectors

A is real selfadjoint positive on L2, and ||A||<=1/5 by the two multiplier bounds and ||T||=1. Therefore S=exp(iA) is unitary. The factorization

    S-I=i A B,    B=integral_0^1 exp(itA)dt=I+C

is correct, and ||C||<=integral_0^1 t||A||dt<=1/10. Thus B is invertible on L2.

The stronger injectivity on distributions is also proved correctly: C is smoothing, so Bu=0 implies u=-Cu is smooth, hence is in L2 and vanishes. If (S-I)u=0, put v=Bu. Then v lies in ker A. Since A v=0, the convergent exponential series gives Bv=v. Hence B(u-v)=0, so u=v. This establishes ker(S-I)=ker A without assuming B has a bounded inverse on every distribution topology.

The extension of S-I and C to distributions is legitimate. In each term of order n>=2, put one smoothing A at each endpoint and bound the middle factors on L2. For any fixed negative and positive Sobolev orders, factorial convergence follows. The n=1 term is already smoothing. Thus the formulas define continuous maps from distributions to smooth functions after subtracting the identity.

Since no nonzero combination of distinct point deltas is an L2 function, the L2 fixed space is zero. Unitarity on L2 and the existence of singular distributional fixed vectors are entirely consistent.

## 4. The analytic-kernel claim survives exponentiation

The coordinate multiplier takes degree l only to l-1 and l+1. Consequently the displayed row and column estimates

    ||P_l A||, ||A P_l|| <= C exp(-l(l-1))

are valid, with the finitely many low degrees covered by C. For n>=2, endpoint factorization yields the claimed product Gaussian bound in l and m. For n=1, an even simpler check is that the row and column estimates imply a bound by their geometric mean, so joint Gaussian decay holds independently of the asserted band support. Summing the factorial coefficients preserves such decay. Polynomial dimension factors and exponential complex harmonic growth are dominated by the Gaussian decay. This proves local normal convergence on the complexified sphere and real analyticity of the kernel.

An independent equivalent check is available: the heat kernel and thus the kernel of A extend holomorphically in both angular variables. On each compact subset of the complexification, the endpoint kernel functions A(z,.) and A(.,w) have bounded L2 norms. For n>=2, the bound

    |A^n(z,w)| <= ||A(z,.)||_2 ||A||^(n-2) ||A(.,w)||_2

gives uniform factorial convergence of the exponential kernel on those compacts. The same argument applies to C. This confirms that smooth functional calculus has not silently been upgraded to analytic smoothing without justification.

## 5. Reciprocity, conjugation and normalization

Let C0 be ordinary complex conjugation and R the antipodal pullback. Each f_j is odd, so the two multiplier signs cancel and RAR=A. Real symmetry gives A^T=A and C0 A C0=A. Therefore

    S^T=S,   R S^T R=S,
    R C0 S R C0=S*,

and J=R C0 S satisfies J²=S*S=I. The transpose is linear, while the adjoint conjugates i; keeping these operations distinct gives the stated signs. These identities extend to the I-plus-smoothing distribution action as well.

With c=k/(2pi), F=(ic)^(-1)(S-I), so S=I+icF. Expanding S*S=I gives

    ic(F-F*)+c² F*F=0,

which is precisely F-F*=ic F*F. The stated reciprocal plane-wave indexing and optical normalization are consistent with A2's time-reversal convention. The construction is not relying on a real-valued kernel: 'real analytic' refers to regularity of the possibly complex-valued kernel.

## First unsupported physical implication

There is no identified critical gap inside the reviewed abstract construction. The first unsupported physical inference would be to assert that this S is realizable by a nonempty sound-soft obstacle, or that it supplies an element of an actual physically extendible bounded-component trace image. Indeed F delta_d=0 would, by Rellich, make the scattered field vanish for that plane; the nowhere-zero incident plane then could not have zero trace on a nonempty obstacle boundary.

Accordingly the result defeats an abstract finite-kernel regularity argument; it does not defeat a stronger argument using the full actual obstacle realization conditions. Original alternatives A/B remain unresolved.

## Reproducibility and evidence limits

The proof is reconstructed above from the exact heat multipliers, multiplier identities, operator factorization and analytic estimates. No numerical spectrum or finite-mode computation establishes the infinite-dimensional claim. The exact A2 file is snapshotted and hashed. Native theorem search returned unrelated functional-calculus/heat results and no result is used as a premise; its raw response is preserved locally. This is a scoped nonauthor review, not a native verifier response or original-goal completion.
