# C093 independent nonauthor physics review

Terminal verdict: **CHECKPOINT**.

Scoped audit finding: **NO_ERROR_FOUND** in the complete A1 diagnostic statement and proof identified below. This is a nonauthor reconstruction, not a native verifier return, formal proof, numerical scattering certificate, or resolution of the original problem. The original A/B remains **UNRESOLVED**.

## Identity, exposure, and immutable object

Role: C093 NONAUTHOR PHYSICS. RH_MODE=RETHLAS_ONLY. Requested model/effort: gpt-6-astra/ultra; effective backend identity UNKNOWN. Read the complete C093 USER_ATTACHMENT.md, BOUNDARY.json, and original data/c018_original/C018_NATIVE_LEAD_001.md before this review. Read the complete FINAL_STATEMENT.md and FINAL_PROOF.md, FINAL_BINDING.json, the author dependency inventory, and both exact algebra source/result pairs. No other reviewer material was read. No repair, new author theorem, verifier request, agent spawn, model session, Git/Goal action, service change, install, or outside-workspace file inspection was performed. The explicitly authorized installed interpreter was executed without inspecting its installation.

Exact reviewed SHA256 values:

| Object under tasks/A1 | SHA256 |
|---|---|
| FINAL_STATEMENT.md | f7e519a752536ac26487b118bbdda77762661f7c539e28e7ddb2168bfcc63805 |
| FINAL_PROOF.md | ee168f9d8271a82761c1d638dbc767f77f6a02f53dfc1891005801c6da154d4a |
| FINAL_BINDING.json | cb1742ebf8258ed2d29b7d8eca3b68db9ac9d5ce9dee4228c8ba7b73ff168cd1 |

The statement/proof hashes agree with the supplied FINAL_BINDING.json. The review applies only to these bytes. The numbered references below refer to FINAL_PROOF.md as read, not to summaries or older candidates.

## Reviewed assertion and exact scope

For the fixed original k>0, d in S2, and coefficient-one incident plane exp(ik d.x), the claimed objects are D1=C and D2=C union A. C is a nonempty ball. A is a positive-volume smooth connected solid, diffeomorphic to a ball and separated from C. Both actual exteriors are connected. The complete added-wall quadratic form Q_boundary(A)[U2] vanishes for every real e, while the complete complex far fields are unequal. Equivalently, the two plane-annihilated fields have equal zero integrated flux on a suitable complete artificial enclosure of A; their Cauchy data do not match.

All four numbered claims of FINAL_STATEMENT.md were checked, including the finite positive geometry, exact root after connecting tubes, and one-active-filled-component topology. The construction belongs to the original obstacle class, but its deliberately unequal data do not meet alternative B and do not establish alternative A.

## Physical conventions and source audit

1. **Original incidence.** P_e=partial_e-ik(e.d) annihilates the original p exactly. The proof does not replace p by a Herglotz wave or adjust its amplitude. The orthonormal coordinates b1,b2,d in construction Section 2 describe vectors only; no unproved transformation of the target occurs. P_e U=P_e s is outgoing. U itself is never treated as outgoing.

2. **Complete wall and sign.** On every material wall U=0 and grad U=nu q, with nu from material to fluid. Differentiating gives partial_nu(P_e U)=e_T.grad_Gamma q-H(e.nu)q-ik(e.d)q. The curvature term contributes no imaginary part to conjugate(P_e U)partial_nu(P_e U). Thus the displayed Q is the exact physical imaginary flux. The inner normal for B minus material is -nu; consequently outer flux minus material flux is zero. This agrees with F6 and P2, lines 104 and 117-125. All enclosure components must be integrated with their own outward normals, as stated.

3. **Actual background.** G_C=Phi+H_C vanishes on the complete wall of C, has the correct pole, and is outgoing. The scaled block equations retain its regular part and every inter-satellite block. Their Neumann inverse computes actual feedback, not a freely chosen density. After tube connection the common total-field forcing remains (partial_r-Lambda)p. No incident source disappears in the zero-extension formulation.

4. **No hidden homogeneous extension.** The material zero extension is used in H1 only. It is not asserted to satisfy a homogeneous second-order equation across a physical wall. The normal sources therefore remain present. V_K tests vanish on the material and yield precisely the exterior Dirichlet problem; they do not erase q delta_Gamma.

5. **Global positivity is consistent with local zero.** The whole-wall identity is Q_boundary(D)(e)=k^3/(16 pi^2) integral [e.(theta-d)]^2 |f(theta)|^2, strictly positive for nonzero e and nonempty D. In the constructed D2 this is Q_boundary(C)[U2]+Q_boundary(A)[U2]. Setting the second term to zero leaves the first term to carry the positive total. Neither equality of the background densities nor equality of the two full far fields was used.

## Independent reconstruction of the carrying estimates

### Outgoing problem and scaled operator

The positive-coefficient formula for |h_l|^2 gives Re(h_l'/h_l) between -(l+1)/t and -1/t. The Wronskian gives Im(h_l'/h_l)=1/(t^2|h_l|^2)>0. These provide the correct O(l+1) DtN bound, nonnegative real boundary contribution in the form, and uniqueness for the homogeneous outgoing problem. No interior material eigenvalue inverse is used.

For small complex t, the author's factorizations of j_l and h_l give

    i t j_l(t)h_l(t)=(2l+1)^(-1) J_l(t) exp(it) H_l(t).

The coefficients of H_l are bounded by 1/r!, and the J_l series is uniformly controlled. Consequently the product is uniformly 1+O(t) over all degrees. This is sufficient for an analytic inverse H^(s+1) to H^s on a fixed small disk. The separated background/inter-satellite kernels are smoothing and analytic with operator norms O(sum |r_i|). Thus the block inversion and parameter derivatives used later really concern the full physical solution.

### Local trace and tensor coefficient

The Wronskian identity yields the normal multiplier -i/(k r^2 h_l(kr)). In degrees 0,1,2 this gives respectively A exp(-ikr)/r, 3 exp(-ikr)/(1-ikr) g.omega, and (5r/2) exp(-ikr)/(1-ikr-(kr)^2/3) T0[omega,omega]. Expanding and using tr T=-k^2 A reproduces

    q=A/r-ikA+3g.omega+r[(5/2)T[omega,omega]+(k^2/3)A]+O_C1(r^2).

The all-degree bound C(2l+1) r^(l-1) rho^(-l) follows by dividing the regular coefficient on a fixed sphere by j_l(k rho) and using the leading positive term in |h_l(kr)|^2. For l>=3 it has a uniform geometric factor after taking out r^2. The regular trace has the required fixed Sobolev bounds. This supports the full C1 remainder, rather than only a truncated multipole calculation.

In Q, the degree-0/degree-1 candidate of order one integrates to zero by parity. The degree-1 self term has a real symmetric coefficient matrix and zero imaginary part. The remaining leading phase term is 4 pi r Im(conj(A)T[e,e]); the pressure term is -8 pi k r(e.d)Re(conj(A)g.e). These reproduce 4 pi r Im(conj(A)P_e^2 v). The largest omitted phase product has size r times r^-1 times r^2=O(r^2), and the pressure errors satisfy the same order.

The apparent singularity at r=0 does not invalidate the IFT. Multiplying the trace by r produces an analytic angular function whose constant term has zero tangential derivative. The constant and linear-in-r terms that could survive division in the integrated phase expression vanish as in F4. The pressure's constant angular integral also vanishes. The resulting Q has an analytic factor r. This is enough for the stated C1 extension of Q_active(a,t)/a, with the full feedback retained.

### Rank, exact disconnected root, and unequal data

The six given rank-one matrices are independent; exact Fraction arithmetic reproduces determinant 64/9. A sufficiently small fixed background ball has f_C=-4 pi b+O(b^2) uniformly in angle, hence all selected angular amplitudes are nonzero. The oscillatory factor exp(ikR(1-d.theta)) allows finite choices approaching each of the six matrices and its negative after positive normalization. Because all chosen directions differ from d, these phase sequences exist. Closeness preserves rank and the positive weights near (1,...,1).

The IFT therefore solves six equations for the exact tensor of twelve physical balls at sufficiently small positive finite a. It does not solve six far-field modes. The leading complete far-field difference is a sum of outgoing Dirichlet Green functions with nonzero coefficients. Such a finite sum cannot have zero far field: Rellich and continuation in the connected punctured exterior would make it zero up to each center, contradicting its nonzero isolated pole. Thus a sufficiently small positive a has genuinely unequal complete far fields, with a positive norm gap on a compact parameter ball.

### Connected endpoint and limiting argument

The geometric construction uses a finite embedded arc and a smooth thickening of a chain of separated balls. The smooth maximum keeps the original balls and adds material only in an O(epsilon) neighborhood of the arc. For each positive epsilon this is a smooth regular neighborhood of a chain, hence a solid ball, separated from C. Its complement has no enclosed cavity; adding the separate background ball leaves the exterior connected. In particular the final added solid has positive volume. None of these facts is inferred from a disconnected or zero-thickness endpoint.

The logarithmic cutoff is the relevant capacity argument. Its gradient cost is bounded by a constant times length(L)/log(rho_epsilon/(C epsilon))+o(1), and its changed volume tends to zero. Multiplication converges for each smooth bounded approximant. The proof correctly uses a diagonal approximation for general H1 functions and does not assume a uniform multiplier estimate that would be false or unproved.

F5 supplies strong recovery functions zero near the limiting finite balls while leaving the outer trace unrestricted. Varying radii eventually lie in those zero neighborhoods. Combining with the cutoff proves both required convergence properties of V_K. In the fixed H1(B_R), the Gårding estimate is uniform. Normalizing a hypothetical unbounded sequence gives a homogeneous limiting exterior solution; outgoing uniqueness makes it zero, and Gårding contradicts its unit norm. The same form identity with strong recovery upgrades weak convergence to strong H1 convergence. These arguments retain the original affine forcing and do not need a uniform boundary regularity constant for the shrinking tubes.

Near the fixed enclosure boundary there is a common material-free neighborhood, so interior elliptic estimates upgrade the convergence to all fixed C^m norms. Outer-sphere trace convergence controls the complete far field through the outgoing representation. Compactness of the parameter set makes both convergences uniform. This supports both the tensor comparison and preservation of the nonzero far-field gap. The flux equality includes the true tube and junction walls, by the exact identity, even though their separate normal derivatives need not be uniformly bounded.

Finally, Q0 has an invertible derivative at its zero. Uniform C0 convergence is sufficient for the displayed Brouwer self-map; derivative convergence for the connected family is not needed. Choosing one sufficiently small but strictly positive epsilon simultaneously preserves the map bound and the far-field gap. Brouwer supplies an exact zero of all six tensor entries in a finite connected physical obstacle with unequal full data. This establishes the stated diagnostic scope.

## Dependencies, errors, and first open implication

The carrying ingredients are all provided in the frozen proof: spherical harmonic identities and their estimates, outgoing representation/uniqueness, the scaled-layer inverse, the full trace expansion, finite-dimensional IFT and Brouwer theorem, elementary Sobolev density/compactness, the explicit cutoff, and the fixed-form convergence argument. The Menegatti-Rondi Neumann theorem is explicitly not imported as a Dirichlet tube theorem. No old project verdict or missing historical file is needed to make the reviewed inference.

No incorrect equation, missing material wall, dropped incident term, hidden resonance restriction, false topology inference, or unsupported implication in the stated diagnostic chain was identified in this review. This is the result of an informal independent reconstruction with exact algebra reproduction, not an assertion of machine verification or global novelty.

There is exactly one first open arrow for any attempted promotion to the original problem:

    complete physical Cauchy compatibility at a hypothetical same-data
    active filled component  -->  a nonautomatic restriction excluding it
    (or an exact admissible realization of a distinct compatible endpoint).

The review does not supply this arrow. The constructed pair has unequal data and different physical background response. It neither models an arbitrary hypothetical same-data pair nor proves that such a pair can be reached from this family. Its one active filled component is a correct topological comparison, not permission to discard the common background or the rest of the coupled Cauchy conditions. It refutes sufficiency of these six integrated flux equalities for matching; it does not refute a statement whose additional hypothesis is actual equality of full far fields. No legitimate original-target implication fails merely because this unequal-data example exists.

## Reproducibility and evidence limit

Byte-identical copies of the two author rational scripts were run inside this review directory using the authorized interpreter. Their copied-source hashes match the originals. Actual output: 126 universal coefficient checks passed; the rank check returned rank 6 and determinant 64/9. SPHERE_MOMENT_CHECK.json and TENSOR_RANK_CHECK.json are the generated output files. The calculations check algebra only, not scattering numerics or analytic estimates; those were reconstructed above.

Commands, run from the generation workspace:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe staged_continuation/continuation_093/reviews/PHYSICS/sphere_moment_check_reproduction.py
    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe staged_continuation/continuation_093/reviews/PHYSICS/tensor_rank_check_reproduction.py

Review files are append-only additions under reviews/PHYSICS. The reviewer did not modify the frozen author input, control state, other workspaces, or other reviews. Actual review completion time and exact bindings are recorded separately. No native verifier return exists for this reviewer task.
