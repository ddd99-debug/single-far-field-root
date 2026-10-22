# Complete proof: two physical return obstructions

This proof supplies both selected parts independently. The scalar coefficient Cj in Part A is unrelated to the self-adjoint operator Crel in Part B. Their far-field normalizations are expressly distinguished. No verifier verdict is a premise. The complete smooth exterior PDE foundation is reproduced at the end from D2's exact Appendix A; the new calculations are below.

## I. Source field on its true complete branch domain
Let zj=cj+i betaj d. For real x, the imaginary part of (x-zj)·(x-zj) is -2betaj(x·d-s0). On P its real value is |x-cj|²-betaj². Therefore off the complete closed disk Kj this expression avoids the nonpositive real axis; the positive-real-part square root is a smooth real-analytic complex function. Its derivatives satisfy grad Rj·grad Rj=1 and Delta Rj=2/Rj, using the complex bilinear dot. Direct differentiation of g(R)=exp(ikR)/R yields g''+2g'/R+k²g=0. Consequently each summand and q solve Helmholtz on the declared domain.

For x=r theta with r large, Rj=r-theta·cj-i betaj theta·d+O(r^-1), uniformly in theta with each fixed finite number of derivatives. Substituting gives the complete Fq in A, and the differentiated Sommerfeld condition. This is an exact outgoing field, not a truncated angular model. The full disks and rims have never been erased; q is not a physical total field in their complement unless the separate sound-soft return is established, which we will disprove.

## II. Exact two-spiral lemma
For r>0 set f(r)=exp(ir)/r. A regular oriented complex plane curve gamma has signed curvature Im(conjugate(gamma')gamma'')/|gamma'|³. Direct differentiation gives
 f'=exp(ir)(ir-1)/r²,
 f''=exp(ir)(2-2ir-r²)/r³,
 |f'|=sqrt(1+r²)/r²,
 Im(conjugate(f')f'')=1/r²,
 kappa=r⁴/(1+r²)^(3/2),
 d kappa/d ell=r⁵(r²+4)/(1+r²)^3,
 I=(d kappa/d ell)/kappa²=(r²+4)/r³,
 I'=-(r²+12)/r⁴<0.
Here ell is arclength in increasing r. The derivative f' never vanishes. Multiplication by a nonzero complex number is an orientation-preserving similarity. Its length factor L changes kappa to kappa/L and d kappa/d ell to (d kappa/d ell)/L², so I is invariant; translations also preserve I.

Claim: for nonzero complex a,b,c, the real solution set a f(r)+b f(s)=c in (0,infinity)² is locally discrete. If solutions accumulated at (r0,s0), one real component of b f'(s0) would be nonzero. The real-analytic implicit-function theorem solves that component as s=sigma(r) near r0. Distinct nearby solutions have distinct r, since the local graph has a unique s for each r. The remaining component restricted to the graph is one-variable real analytic with accumulating zeros, hence identically zero on an interval. This last fact follows directly from the first nonzero Taylor coefficient of a nonzero analytic function; the analytic graph is furnished by the analytic implicit-function theorem for a nonzero first derivative.

We now have the regular-curve identity a f(r)=c-b f(sigma(r)). Differentiating shows sigma' is never zero. Both curves, in their own increasing parameters, have positive signed curvature: multiplication by -b is a rotation/scaling, not a reflection. Under reparameterization the signed curvature changes by sign(sigma'), so equality forces sigma'>0. Their intrinsic I values agree, giving I(r)=I(sigma(r)). Strict monotonicity forces sigma(r)=r. Then (a+b)f(r)=c on an interval; differentiation gives a+b=0 and then c=0, contradiction. The claim follows. Both nonzero coefficients and nonzero constant are essential. If a coefficient is zero a fixed-radius equation need not be discrete in two variables; no such extension is used.

## III. Complete equatorial zeros and planar topology
On P outside K, R1,R2 are positive real and p=P0=exp(iks0) is a fixed nonzero number. Set r=kR1 and s=kR2. The zero equation is
 (kC1)f(r)+(kC2)f(s)=-P0.
It has locally discrete positive radius pairs by II. The map x in P ->(r,s) has fibers of cardinality at most two: |x-c1|²=beta1²+(r/k)² and |x-c2|²=beta2²+(s/k)²; subtracting gives a genuine line because c1!=c2, and intersection with either circle gives at most two points. A convergent sequence of distinct planar zeros would yield a sequence of positive radius pairs tending to a solution. Local isolation forces that pair to be constant eventually, contradicting finite fibers. Thus Z is locally discrete. It is relatively closed by continuity.

The set M=P outside (K union Z) is path connected. The complement of two disjoint closed disks is an open path-connected planar set (straight paths can be detoured around the two disks). Given two points outside Z, choose a compact path in that set. It has positive distance from K. A small compact tube about the path remains outside K and contains only finitely many Z points: otherwise compactness would give an accumulation point outside K, contradicting relative closedness and local discreteness. Small planar detours around those finitely many points give a path in M. This reasoning allows infinitely many zeros globally and accumulation at the source disks; it assumes no smoothness of any planar section of a physical obstacle.

## IV. Actual physical return without a disk-enclosure premise
Suppose some nonempty admissible D had scattered far field Fq. Let U=p+s be its actual complete solution. Outside a sufficiently large ball, s-q is outgoing with zero full far field. The full spherical Rellich argument in the appended foundation gives s=q there. Analytic continuation gives U=p+q only in the unbounded component of the true common fluid G_D outside K.

Let F_infty be the unbounded component of P outside (closure D union K). It exists and is unique because the removed planar set is compact and the complement of a large planar disk is connected. Any point of F_infty has a planar path to the far exterior, all inside the true common fluid. Hence U=p+q on F_infty. No hidden-fluid equality is inferred.

If y belongs to the planar boundary of F_infty and lies outside K, then y belongs to closure D: otherwise a connected small planar ball in the open complement meeting F_infty would place y inside that same component, a contradiction. It cannot lie in interior D because fluid points of F_infty approach it. It is therefore on the actual complete material wall. The smooth physical Dirichlet trace, and continuity of q away from K, imply p(y)+q(y)=0. We have proved boundary_P F_infty outside K is contained in Z.

Now F_infty intersect M is relatively open and relatively closed in M; its relative boundary is empty by the preceding inclusion. It is nonempty: far out in P, |p|=1 and |q|<=|C1|/R1+|C2|/R2 tends to zero, with no material present. Connectedness from III yields M subset F_infty. Consequently closure D intersect (P outside K) is contained in the locally discrete Z.

Take any unit v tangent to P and y=c1+beta1 v on the first rim. This point cannot be in interior D, for an open material neighborhood would contain a planar open subset outside K inside the discrete Z. Thus y is in actual fluid or on its smooth one-sided wall. For t>0 small take x_t=c1+(beta1+t)v. Disk separation keeps x_t outside both disks, and
 R1(x_t)=sqrt(2beta1 t+t²)->0,
 R2(x_t)->sqrt(|y-c2|²-beta2²)>0.
The reverse triangle inequality gives
 |p(x_t)+q(x_t)|>=|C1|/R1(x_t)-1-|C2|/R2(x_t)->infinity.
In particular all sufficiently small x_t are outside Z; they belong to M subset F_infty and are genuine fluid points accessible from infinity. Equality there forces |U(x_t)|->infinity. Interior regularity, or smooth Dirichlet regularity up to the actual wall, makes U bounded on an exterior neighborhood of y. Contradiction. This proves Part A without source containment, a selected enclosing surface, boundary connectedness, or continuation through any solid/disk.

## V. Actual reflected pair and its complete relative spectrum

# Actual nonnested reflected pair: infinitely many signed relative channels

AUTHOR_RESEARCH, C087 lead follow-through. This is a fully solved physical covariance/uniqueness diagnostic, not an original same-data pair and not a free abstract unitary matrix. It tests extending the nested finite-negative-correction route to general comparison geometry.

Fix original k>0,d and choose a unit e perpendicular to d. Put D1=B_(2/k)(-4e/k), D2=B_(2/k)(4e/k). Both complete smooth balls are disjoint, with connected individual and common exteriors. Reflection R x=x-2(e·x)e swaps them and preserves the ORIGINAL plane exp(ikd·x). Let Jg(omega)=g(Romega), unitary self-adjoint on angular L2. Use D2 relative-proof normalization s=e^(ikr)F_jg/(4pi r), c=k/(8pi²), S_j=I+icF_j, K=S1*(F2-F1), C=(K+K*)/2. All full responses and all angular modes are retained.

## 1. Exact anti-symmetry
Physical reflection covariance gives S2=J S1 J; this follows by substituting U1^g(Rx), whose incident density is Jg, in the full second Dirichlet problem. Complete exterior uniqueness fixes the solution, with no extra measured data. Let T=S1*S2=I+icK. Physical unitarity gives T unitary. Hence C=(T-T*)/(2ic), and
 J T J=S2*S1=T*, so J C J=-C.
C is compact self-adjoint with smooth kernel.

## 2. C has infinite rank for the actual pair
The coincidence kernel ker(F2-F1) on L2 is finite-dimensional. Indeed if g is in it, actual fields agree on the connected common exterior by Rellich. U1 is defined and analytic on the whole ball D2 because the closed balls are separated; its full trace on boundary D2 equals the zero trace of U2. Thus U1|D2 belongs to the finite full Dirichlet eigenspace E(D2,k²). The restriction map from ker(F2-F1) into E is injective: if U1 vanishes on that ball, continuation in connected G1 makes U1 zero; then the entire Herglotz incident Hg equals an outgoing field outside a ball. An entire outgoing homogeneous Helmholtz solution is zero by imaginary flux and spherical Rellich, so Hg=0 and g=0. Herglotz injectivity follows by the complete spherical harmonic expansion (each coefficient is a nonzero multiple of g_lm times j_l(kr), which is not identically zero). E is finite-dimensional by H01 compact embedding and the eigenfunction energy identity. No spectral nonresonance or truncated channel assumption is needed.

Consequently F2-F1 has infinite rank. So does T-I=ic S1*(F2-F1). If C had finite rank, the compact normal operator T-I would, by its orthogonal spectral decomposition, have only finitely many nonzero eigenvalues except possibly those with Im(T-eigenvalue)=0. The latter can only be T-eigenvalue -1 (the value+1 gives zero difference), and -1 has finite multiplicity because T-I is compact. All other nonzero eigenvalues contribute nonzero C-eigenvalues. Thus C finite rank would force T-I finite rank, contradiction. Equivalently, this is the continuous functional calculus for the unitary I+compact T. Therefore C has infinite rank.

By J C J=-C, every nonzero eigenvalue lambda is accompanied by -lambda with the same multiplicity. Infinite rank now implies infinitely many positive and infinitely many negative eigenvalues. Neither C nor -C can become nonnegative after ANY finite-rank self-adjoint correction: choose a negative spectral subspace of dimension greater than the correction rank and a nonzero vector in its intersection with the correction kernel. This rules out a general finite-exception positive-form extension of the nested argument on this actual nonnested family.

## 3. Actual original-plane consequence
The original distribution delta_d is reflection-invariant because Rd=d. Take smooth J-invariant probability caps tending to it. Anti-symmetry gives <Cg,g>=0 for each cap, and the smooth-kernel limit yields <C delta_d,delta_d>=0 exactly.

Nevertheless the full actual plane-wave residual is nonzero. Translation covariance between the two balls gives f2(theta)=exp(-8i theta·e) f1(theta), in the stated full-normalization convention. The far field f1 is nonzero analytic: zero would force the scattered field zero and contradict its whole trace -p. The nonconstant phase cannot equal one on an open patch where f1 is nonzero. Thus f2-f1 is a nonzero full function.

Unitary relative scattering gives Im K=(c/2)(F2-F1)*(F2-F1). Its smooth diagonal at d is therefore Im<K delta_d,delta_d>=(c/2)||f2-f1||²>0. Thus zero of the relative REAL energy at the original plane is not a same-data condition. The full imaginary part correctly retains the nonzero physical residual. No individual incoming field has been called outgoing.

## 4. Carrying proof and scope
The exact full exterior existence/regularity, unitarity constants, complete spherical Rellich, and smooth angular kernels are those reconstructed in tasks/D2/RELATIVE_PROOF_V2.md Appendix A, read completely by the lead. If this candidate is submitted, append those full arguments rather than importing a verdict. The finite eigenspace and Herglotz-injectivity arguments above are complete at their stated classical scope and are not claimed new. The new test is the exact physical anti-symmetry plus infinite signed spectrum and its original-plane zero-real-energy witness.

The obstacles are not asserted same-data; their complete difference is proved nonzero. Balls and reflection serve as hostile exact diagnostics for a proposed GENERAL comparison-energy implication, not as a counterpair search family. No arbitrary operator, deleted background, changed incidence, or near-root is used. This does not exclude a nonlinear/data-specific mechanism exploiting the complete complex relative response. Original UNRESOLVED. First failed arrow: nested identity-plus-compact positivity can be transferred to arbitrary nonnested geometry with only finitely many exceptional channels. The exact actual pair above disproves that arrow.


# Carrying foundation reproduced in full

The following exact Appendix A is reproduced from tasks/D2/RELATIVE_PROOF_V2.md. Its internal section references preserve the original source text. Only the stated smooth exterior theory, full angular kernels, Rellich, and unitarity constants are carrying here; its earlier verdict is not a premise.

## Appendix A. Carrying exterior PDE foundations and normalization

This appendix records the exact elementary exterior facts used above. All boundaries in the selected theorem are compact C∞ boundaries, all real wave numbers are positive, and the real-frequency exterior is connected. These facts are not being inferred from a verifier verdict or from another author's summary.

### A1. Local regularity, traces and continuation

A weak H¹ solution of (Δ+k²)u=0 in an open set is smooth and real analytic there. One direct reduction is to V(x,t)=e^(kt)u(x), which is distributionally harmonic in four dimensions. Mollification, the harmonic mean-value identity and the Poisson formula on smaller balls give smoothness and convergent local power series; restrict t=0. A solution vanishing on an open subset of a connected domain therefore vanishes on that domain by continuation of its convergent power series along overlapping balls.

On a smooth boundary collar, the local elliptic estimate needed in section4 is: if z∈H¹, z has zero Dirichlet trace, and (Δ+k²)z=f with f∈H¹, then on every smaller collar

    ||z||_H³ <= C(||f||_H¹ + ||z||_H¹(larger collar)).

To obtain it, flatten the boundary in a finite C∞ atlas, multiply by an interior collar cutoff, and apply tangential difference quotients to the weak equation; the zero Dirichlet trace is preserved by tangential differentiation. The energy estimates control two tangential derivatives and their first gradients. In the flattened equation, the coefficient of the second normal derivative is bounded away from zero, so the equation recovers the two-normal derivative from tangential second derivatives, first derivatives and f. Differentiating that relation once, using the tangential bounds and f∈H¹, recovers all third derivatives. Absorbing cutoff and smooth-coefficient commutators on the larger collar gives the stated estimate. Iteration gives C∞ boundary regularity for smooth Dirichlet data and smooth forcing. The estimate requires no analyticity of the boundary.

The trace map H¹→H^(1/2) and a bounded right inverse can be seen in a half-space by extending tangential Fourier data with the factor exp(-t sqrt(1+|ξ|²)); its H¹ energy is equivalent to the H^(1/2) boundary norm. Flattening and a partition of unity yield the stated maps on every compact smooth wall. The normal trace of an H³ function is H^(3/2). Bounded smooth domains admit bounded H¹ extensions by reflection in boundary charts; Fourier truncation on a containing cube then proves compactness of H¹→L². These observations also justify compactness of a gain-of-one surface Sobolev embedding used below.

For smooth incident data, the exterior solution is smooth up to each complete original wall. Since its Dirichlet trace is zero, normal coordinates give U(s,t)=t∫_0^1∂_tU(s,λt)dλ on the fluid side. Its extension by zero to the material side is locally Lipschitz. Integration by parts against a compact smooth test function gives exactly

    (Δ+k²)W=(∂_ν U)δ_(∂D),

where ν points out of material. There is no derivative-of-delta term because the value trace is zero. If both value and normal traces vanish on a boundary patch, extension by zero across that patch is a weak homogeneous Helmholtz solution. The analytic continuation just proved then gives local Cauchy uniqueness. This also applies to an interior solution with zero Cauchy data and does not require an analytic wall.

### A2. Outgoing expansion, Rellich and exterior Dirichlet uniqueness

For an outgoing solution outside a containing sphere, exterior Green representation using Φ_k(x,y)=e^(ik|x-y|)/(4π|x-y|) is

    u(x)=∫_(Σ_R)[u(y)∂_(ν_y)Φ_k(x,y)-Φ_k(x,y)∂_νu(y)]ds_y,

where ν_y is the outward normal of the containing ball. This follows from Green's second identity on the region between Σ_R and a larger sphere and the outgoing condition; the far outer boundary terms cancel in the limit. Expanding the kernel on the fixed compact Σ_R gives, uniformly in θ and after radial differentiation,

    u(rθ)=e^(ikr)f(θ)/(4πr)+O(r^-2),
    ∂_ru(rθ)=ik e^(ikr)f(θ)/(4πr)+O(r^-2),

with f smooth in θ. The boundary integral and its differentiated kernels also show continuous dependence of f in every angular C^m norm on the fixed boundary Cauchy traces.

If an outgoing field has f=0, expand it on each outer sphere in the complete spherical harmonics Y_lm. Each radial coefficient solves the spherical Bessel ODE, and its outgoing condition leaves only a multiple of h_l^(1)(kr). The coefficient of e^(ikr)/r is the same nonzero constant multiple of that multiple, namely (-i)^(l+1)/k. Thus f=0 makes every outgoing coefficient zero. Completeness gives u=0 outside the sphere. Interior analytic continuation then gives u=0 on its connected true exterior. This is the needed Rellich argument.

For an outgoing homogeneous Dirichlet solution in G_D, Green's identity on B_R\closure(D) gives

    Im∫_(Σ_R)∂_ru conjugate(u)=0,

because the **whole** material boundary has zero trace. Passing to infinity using the preceding expansion yields

    k/(16π²)||f||²_L²(S²)=0.

Rellich and connected-exterior continuation give u=0. The proof neither deletes any material component nor imposes a radiation condition on a total field.

### A3. Existence, continuity and boundary smoothness of the exterior solution

Here is a standard combined-layer construction with its injectivity argument included. Write S_k and D_k for the single- and double-layer potentials built with Φ_k and the outward material normal. On a compact smooth surface their boundary traces satisfy

    γ_ext D_k=(1/2 I+K_k), γ_int D_k=(-1/2 I+K_k),
    γ_ext S_k=γ_int S_k=S_k,
    ∂_ν^ext S_k-∂_ν^int S_k=-I,
    ∂_ν^ext D_k=∂_ν^int D_k.

These jumps follow by isolating a flat tangent-plane patch: the leading normal kernel is the half-space Poisson kernel with total mass one-half on each side; the remaining curvature kernel is weakly singular and has the same trace from both sides. In local surface coordinates S_k and K_k have at worst an integrable 1/|x'-y'| singularity. The tangential Fourier transform of that leading kernel has order -1; localization and smooth remainders give bounded H^s→H^(s+1) maps. In particular K_k and S_k are compact on H^(1/2), and the potential with H^(1/2) combined density is H¹ on either side up to bounded collars, with the displayed traces. These are the layer estimates required in this construction; their local derivation is independent of any obstacle inverse theorem.

For prescribed Dirichlet f∈H^(1/2)(∂D), seek

    w=D_kψ-iS_kψ,
    (1/2 I+K_k-iS_k)ψ=f.

The boundary operator is Fredholm of index zero since it is one-half the identity plus a compact map. To prove injectivity, suppose its right side is zero. By A2 the exterior potential is zero. The jumps then give w_int=-ψ and ∂_νw_int=i w_int on the complete interior wall. The imaginary part of interior Green's identity is

    ∫_(∂D)|w_int|²=0.

Hence both interior Cauchy traces vanish. The zero-extension Cauchy argument of A1 gives w_int=0 in every material component, so ψ=0. Fredholm index zero proves existence and bounded inverse for every real k>0, without an interior Dirichlet eigenvalue exclusion. The resulting potential is outgoing and A2 gives uniqueness. The bounded inverse and layer bounds give continuity from H^(1/2)(∂D) to H¹ on fixed closed exterior collars and to the smooth far field.

If f is smooth, the equation ψ=2f-2(K_k-iS_k)ψ bootstraps ψ through all Sobolev orders, and the layer traces plus local elliptic estimates give smoothness of w up to the original wall. Since e^(ikx·ω) is smooth jointly in x and ω on compact x-sets, differentiating its parameter ω and using the same bounded solution map proves the smooth angular kernels used in the main proof. Smoothness and compactness of F_D then follow from the fixed-surface far-field representation in A2.

For Yukawa parameter i, existence and decay may instead be constructed variationally. Extend h∈H^(1/2)(∂D) to a compactly supported H¹ function near the wall and solve for the zero-trace correction using the coercive form ∫_(G_D)(|∇w|²+|w|²). The Hilbert-space Riesz representation theorem yields the unique H¹ exterior solution. Green's identity, justified first on large truncated domains and then by H¹ decay, gives

    -<Λ_(D,i)^ext h,h>=∫_(G_D)(|∇w|²+|w|²).

The bounded trace extension and the variational estimate prove the bounded DtN map and the energy identity used to define b_i. The boundary estimates in A1 apply equally to this parameter.

### A4. Physical unitarity with all constants

For g∈C∞(S²), choose polar coordinates about θ and let a_θ(t) be its azimuthal average at ω·θ=t. Its endpoint values are a_θ(1)=2πg(θ), a_θ(-1)=2πg(-θ). Integration by parts twice gives

    Hg(rθ)=(2π/(ikr))[e^(ikr)g(θ)-e^(-ikr)g(-θ)]+O(r^-2),

uniformly with radial derivatives. Combining this with the f-normalized scattered expansion yields outgoing and incoming total coefficients

    A=(-2πi/k)[I+ikF_D/(8π²)]g=(-2πi/k)S_Dg,
    B=(2πi/k)g(-θ).

The imaginary Green flux of the total physical solution is zero because its value trace vanishes on **every** physical wall. In the limiting outer flux, outgoing/outgoing and incoming/incoming terms contribute k(||A||²-||B||²); the two mixed oscillatory contributions have zero imaginary part (or cancel directly). Thus

    0=(4π²/k)(||S_Dg||²-||g||²).

Density extends this isometry to L²(S²). Because F_D is compact, S_D=I+icF_D is Fredholm of index zero. An isometry is injective; index zero makes it surjective, hence S_D is unitary. This proves both S_D*S_D=I and S_DS_D*=I with c=k/(8π²).

For distributional inputs, no norm conservation statement about ||δ_d|| is made. After cancelling the identity, both unitary equations are equalities of smooth-kernel operators. Equality on L² implies equality of their smooth kernels everywhere, so the operator identities extend to distributions by kernel pairing. Physical compact-region convergence for cap approximants follows from A3; this is the only passage to the original plane used above.

Finally, the polarized total-flux limit used in (R4) is obtained by the same outgoing/incoming expansion for U_2 and U_1. Their common incoming term gives ||g||² and their outgoing cross term gives <S_2g,S_1g>. Its coefficient 8π²i/k is twice the imaginary-flux coefficient, exactly as displayed in section2. This completes the physical foundations needed by the selected theorem.


# Final scope and source record

Parts A and B follow from the complete arguments above. The first is a source-family exclusion; the second is a fully physical unmatched countertest to a general comparison-energy proposal. Neither supplies original uniqueness or a same-data counterpair. The auxiliary source coefficients in A are never promoted to actual boundary controls; in B every field is the actual complete response. No angular truncation, approximate residual, topology change, or unavailable old proof is used. Native theorem searches for the two new statements returned unrelated results, saved under sources/. The source/curvature and reflected-ball arguments are proved directly; no external novelty assertion or paper theorem is imported. The complete source-family proof uses no claim about finite multipoles at one center from REQ2, and no acceptance from REQ3 is substituted for its fully reproduced foundation. Original UNRESOLVED.
