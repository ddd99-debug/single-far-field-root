# Independent physics review: affine finite-type follow-through

Terminal verdict: **CHECKPOINT**. This is a nonauthor mathematical review of the scoped affine theorem, not a native-service verdict. No critical error or substantive gap was found in the exact affine statement with its additive precision fixes. The original obstacle problem remains unresolved.

Configured gpt-6-astra/ultra; backend UNVERIFIED; RH_MODE=RETHLAS_ONLY. The separate complete-flow construction described below is explicitly **AUTHOR_RESEARCH**, not a result independently certified by this reviewer.

## Exact read and authority boundary

The affine derivation was reconstructed independently and persisted before reading the mature author files. I then read the complete global_followthrough STATEMENT.md and PROOF.md, the exact computation source/output, ADDENDUM.md, and the original and corrected scope countertests. The previously supplied B4 CARRYING_FOUNDATIONS.md was read in full. For the new non-affine construction, phase013 S.md and P.md have now both been read completely; the earlier review had read only P Section 6. I did not read or use the old phase035/059/060 rotation proofs as premises, nor the phase013 SV/PV vortex proof or its verifier JSON. No old verifier verdict or author consensus was used as a premise.

READ_MANIFEST.json binds every source read. The controlling affine source hashes are:

- STATEMENT.md: `5f47feed066f1faf2d6a810bfbee9d32f60c0c188157afbf7ad1fe00db62f1cf`.
- PROOF.md: `f6e4ced71fc6632f5c925701aec3816dc93693e9349ff5e8c44988ad07b96e6e`.
- ADDENDUM.md: `f31a38edcdfc26116d21e15a9c67a0e2c762548598f60349fb0d58349da7a123`.

The affine statement requires a nonempty actual smooth sound-soft obstacle, the original unit plane, a nonzero REAL affine vector field, a nonzero polynomial with COMPLEX CONSTANT COEFFICIENTS, and a complete identity on an exterior open set. None of those hypotheses has been weakened in this review.

## Independent reconstruction of the affine proof

### Full germ and arbitrary real A

P(L)U is real analytic in the connected actual exterior because U is analytic and all coefficients of P(L) are polynomials. Its open-set identity continues globally as an analytic identity. No claim that P(L)U solves Helmholtz is needed. A degree-zero nonzero P is impossible from the plane-plus-decay behavior.

For monic P of degree N>=1, the coefficients in the order-j derivative terms of L^N have polynomial degree at most j. The leading plane term has degree N and equals (ik d dot A x)^N p whenever A^T d is nonzero. Every scattered derivative of fixed finite order is O(1/r), so P(L)s=O(r^(N-1)). Along a ray with d dot A theta nonzero, the degree-N plane term cannot be canceled. Thus A^T d=0 without assuming symmetry, normality, diagonalizability, or a particular Jordan form of A.

The additive differentiated-kernel expansion is sufficient for all remaining derivative estimates. After exp(ikr) is factored out, the fixed compact-source kernel has a convergent expansion in 1/r with uniformly smooth angular coefficients, and each radial derivative of its remainder gains the stated inverse power. Applying finitely many affine derivatives, even with linearly growing coefficients, therefore gives the asserted leading term

    exp(ikr) r^(N-1) (ik theta dot A theta)^N f(theta)

and its O(r^(N-2)) remainder. This is an asymptotic of the actual full field, not a finite-mode substitution.

### The exceptional degree-one case

For N>=2, division by exp(ikr)r^(N-1) eliminates the bounded plane contribution. If the symmetric part of A is nonzero, the quadratic form q(theta)=theta dot A theta is nonzero on a dense spherical set, hence the leading relation q^N f=0 forces the continuous full far field f to vanish everywhere. Rellich then forces s=0, contradicting the original whole physical zero trace because the plane never vanishes.

For N=1 the plane and leading spherical terms have equal size, so the above domination argument cannot be used. The author correctly handles this by radial averaging at any fixed theta with theta dot d!=1. The average of the nonconstant exponential frequency is O(1/R), including its exact dependence on the fixed nonzero frequency difference. The remainder is also O(1/R). This forces P(ik b dot d)=0; then q f=0 and the previous contradiction applies.

An independent shorter check reaches the same conclusion: after A^T d=0, evaluate along theta=d. Then q(d)=0, so Ls=O(1/r) there, and the plane term directly forces P(ik b dot d)=0. This confirms that the author's averaging does not hide an exceptional forward ray or an amplitude cancellation. Both routes establish that A is skew.

### Killing derivatives and the exact screw geometry

For skew nonzero A, writing A x=omega cross x and o=(omega cross b)/|omega|^2 gives A o=-b_perp. The remaining vector field is rotation about the translated axis plus its constant axial drift. A^T d=0 makes d parallel to that axis. The center sign and pitch decomposition are correct.

Every fixed angular derivative of the compact-source outgoing kernel is O(1/r): every positive angular derivative of |x-y|, with x=r theta about the chosen center and y fixed on the source sphere, is O(1). Cartesian derivatives and source-normal derivatives preserve this order. Thus all fixed Killing iterates of s are O(1/r), despite the rotational coefficients growing linearly. The global identity gives P(ik b dot d)=0 and hence P(L)s=0. This includes a translation perpendicular to d; annihilating the plane alone does not save that case.

### Bilateral ODE decay and complete actual exterior orbits

Here is an explicit independent proof of the ODE fact. A solution of P(partial_t)y=0 is a finite sum p_j(t)exp(lambda_j t), after equal roots are combined. Suppose a nonzero such sum tends to zero as t tends to +infinity. If the maximal real part sigma among its nonzero terms were nonnegative, divide by exp(sigma t)t^q, where q is the largest polynomial degree among the terms with that real part. The quotient tends to zero, but equals a nonzero finite trigonometric polynomial plus o(1). Its mean square on [R,2R] tends to the positive sum of squared leading coefficients, a contradiction. Thus all nonzero terms must have strictly negative real parts. Applying the same reasoning to y(-t), which also tends to zero at +infinity, requires all those real parts to be strictly positive. No nonzero term remains. This covers repeated, real, and purely imaginary roots.

The exterior trajectories used in the proof are legitimate. For translations, all lines whose perpendicular distance from an enclosing axis exceeds an enclosing radius stay in actual fluid and escape at both ends. For genuine screws, all points with transverse distance from the screw axis exceeding the enclosing radius have complete helical trajectories in the actual fluid and escape at both ends. Restricting s to each trajectory gives exactly the constant-coefficient ODE, with bilateral O(1/r) decay, so the restrictions vanish.

I identified one initial wording issue: varying angle and axial position on a single fixed-radius cylinder gives a surface, not an open set. ADDENDUM.md explicitly takes **all** transverse radii rho>R and identifies the resulting open exterior set. This fully resolves the issue. No orbit through a physical solid, obstacle invariance, or equality in a hidden comparison pocket is used.

Analytic continuation therefore excludes translations and nonzero pitch. What remains is a nonzero pure rotation aligned with d, with P(0)=0.

### Finite angular support and surviving exception

Outside a sufficiently large ball centered on the chosen axis, each complete rotational orbit stays in G. Integrating its periodic ODE against exp(-im phi) gives P(i|omega|m) times the Fourier coefficient equal to zero. A nonzero polynomial has only finitely many such integer roots. Repeated roots do not introduce nonperiodic polynomial factors. The statement correctly retains possible nonzero angular modes and does not assert axisymmetry.

The ball example is an actual physical exception: aligned rotations preserve its whole boundary, the original incident plane, and radiation, so direct uniqueness gives LU=0. The nonempty-obstacle assumption is essential in the exclusion of non-Killing generators. As an exact hostile test, for the empty obstacle U=exp(ikz), transverse dilation L=x partial_x+y partial_y satisfies LU=0 although A is not skew. The selected theorem excludes that case explicitly.

## Actual computations and scope repairs

The supplied exact_test.py was copied into this directory and executed with the permitted installed interpreter. It completed without assertion failure and reproduced the author JSON byte for byte, SHA-256 `7e93d7dc139ad56f50852bb72a0509bd48c05a69a36beab28be96597faab71a1`. The source, stdout and JSON are retained. It checks 84 exact monomials in each of six affine cases, plus rational affine geometry. These checks support the displayed operator identities; they are not a physical scattering computation or proof of the classification by sampling.

The terminology repair in ADDENDUM.md is necessary and sufficient: P has constant coefficients, rather than necessarily being a degree-zero constant polynomial. The exact selected statement already states this correctly.

The original scope countertest cited unsubmitted S2/P2 material for a physical vortex. The author's V2 explicitly corrects that provenance to SV/PV. I have not independently reviewed that vortex certificate, and do not assign its historical service outcome to this new result. The identities for grad(Re U) cross grad(Im U) are independently exact for every actual U. My separate nonzero example instead uses the fully read S/P boundary-phase construction, as specified next.

## Separate author research, requiring another reviewer

At the lead's request I wrote a separate new full statement and proof:

`AUTHOR_RESEARCH_COMPLETE_FLOW.md`

SHA-256: `3f0af4e2cadef547bb20344753250dec673be83cc26bca0b536562a70f2be8db`.

Its role is explicitly AUTHOR_RESEARCH; this report does not certify my own construction. The lead is routing it to R_DEPENDENCY for an independent check. It is outside every service A--C request and all frozen request-1 material.

The object gives the full smooth-wall zero, W^{1,infinity} zero-extension, complete ODE, exterior invariance, analytic-flow and volume-preservation argument for X_U=grad(Re U) cross grad(Im U). Nontriviality comes from phase013 S/P's actual nonzero boundary-normal phase gradient: in normal/tangential coordinates U=n f+O(n^2), the determinant Im(conj(partial_n U)partial_s U)=n Im(conj f partial_s f)+O(n^2) is nonzero just outside the wall. Its fixed-k transformation and source hypotheses are stated explicitly. The physical example is zero-free, so no imported vortex is needed.

This potentially strengthens the nonlinear-flow hostile test, while remaining wholly separate from the affine theorem. A statement that completeness is merely "not asserted here" is compatible with the author's V2 scope. A blanket mathematical claim that completeness cannot follow from the physical wall and decay hypotheses would require correction; the new object presents the additional argument. Neither complete nonlinear flow nor local rank two supplies a second zero wall or bounded global nonzero component.

## First unsupported original implication

Exactly the first unproved arrow for the affine route is:

> An arbitrary actual bounded global nonzero component, with its whole physical zero boundaries, supplies a nonzero affine L and nonzero constant-coefficient polynomial P satisfying the full open-set identity P(L)U=0.

Finite dimensionality of the Dirichlet eigenspace does not establish this. A Killing derivative can fail to preserve the whole zero trace; a non-Killing derivative can also fail to preserve the Helmholtz equation, as the exact dilation commutator shows. The new affine theorem sharply restricts an annihilator **if supplied**, but does not produce one. Its allowed aligned-rotation exception is also retained honestly.

There is no scoped mathematical failure remaining in the affine argument after the explicit addendum. There is also no resolution of either original alternative. No native verifier, new agent/model session, installation, Git/Goal operation, or alteration of the frozen request was performed by this review. Native memory was appended as authorized; memory_init was not called in this follow-through. One prematurely supplied manual timestamp in the initial append was immediately corrected by a second append using the actual tool timestamp, with both records preserved.
