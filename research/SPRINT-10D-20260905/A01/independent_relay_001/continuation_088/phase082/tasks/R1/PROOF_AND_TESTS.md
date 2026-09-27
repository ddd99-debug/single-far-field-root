# Full polarization, actual Cauchy data, and cross-wall resonance transfer

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH; no independent verification claimed. Original problem remains UNRESOLVED. The exact original problem is unchanged. This is a scoped interface audit and exact hostile test, not an original uniqueness theorem or a same-plane counterpair.

## 1. Hypotheses and notation

Fix k>0. D1,D2 are bounded open sets in R3 with complete one-sided C-infinity boundaries Γ1,Γ2 and connected exteriors Gj. Material or boundary connectedness, nesting, transversality, finite intersection complexity, and the absence of hidden common fluid are not assumed.

For smooth h on S2 put Hh(x)=∫ exp(ik x·ω)h(ω)dω. Uj^h=Hh+sj^h is the actual sound-soft total field on Gj, qj^h=∂νj Uj^h on the whole Γj, with νj pointing out of material. Wj^h is Uj^h on Gj and zero on Dj. Only sj is outgoing.

Normalize sj^h(rθ)=exp(ikr)(Fj h)(θ)/(4πr)+O(r^-2), put c=k/(8π²), Sj=I+ic Fj and K=S1*(F2−F1). All Hilbert products are linear in the first variable. For Sobolev boundary dualities, the displayed integral ∫a conjugate(b) means the continuous H1/2,H−1/2 pairing when a is the trace and b the density, and the reversed pairing when their roles are reversed.

The carrying C087 source is the complete staged `C087/phase081/SUBMITTED_PROOF_REQ3.md`, read with its statement and actual resp3. Its Appendix A provides exterior solvability, boundary regularity, outgoing expansions, Rellich, and unitarity in this normalization. These are mathematical dependencies; the old verdict itself is not a proof premise. No external retrieved paper is imported below.

## 2. The precise trace interface

For every smooth h, Wj^h is H1_loc(R3), indeed locally Lipschitz. In a smooth normal collar Uj(s,t)=t a(s,t) for t≥0, with a smooth, while Wj(s,t)=t_+ a(s,t) after a smooth extension of a. Thus the weak derivative has no value jump, and integration against compact smooth tests gives

    (Δ+k²)Wj^h=qj^h δΓj.                         (2.1)

Every original smooth compact Γi has a bounded H1-neighborhood-to-H1/2(Γi) trace map. Hence γi Wj^h is a well-defined H1/2 trace even when the two walls coincide on a patch, touch to infinite order, or intersect infinitely many times. No trace on a rough union boundary is used. In particular

    T12 h=(q1^h,γ2 W1^h)
       ∈H−1/2(Γ1) × H1/2(Γ2).                  (2.2)

For smooth angular input, q1 is smooth, but the cross trace need not be smooth: restricting t_+a to the other surface can produce a kink. It is therefore not legitimate to replace the H1/2 trace by an unqualified globally smooth cross-wall Cauchy datum. Smooth angular dependence holds as a map into the stated spaces; it does not remove spatial crossing singularities.

For the dual pair (f,t)∈H1/2(Γ1)×H−1/2(Γ2), define

    B_(f,t)(h)=<f,q1^h>−<t,γ2 W1^h>.             (2.3)

No restriction t·1_(Γ2∩G1) of a general H−1/2 density is required. Such multiplication is not justified on an arbitrary intersection set. The whole-surface source tδΓ2 and global H1 traces are the correct interface.

## 3. Full complex polarization, with signs and normalization

Use W1^h as a weak test for U2^g on its own smooth truncated exterior B_R\closure(D2). The zero extension makes the volume integral

    a_R(W2^g,W1^h)=∫_(B_R)(∇W2^g·∇conjugate(W1^h)−k²W2^g conjugate(W1^h)).

Green on that original exterior gives

    a_R=∫_(∂B_R)∂r U2^g conjugate(U1^h)−<q2^g,γ2W1^h>.

Green on the other original exterior, conjugated, gives

    a_R=∫_(∂B_R)U2^g ∂r conjugate(U1^h)−<γ1W2^g,q1^h>.

Subtracting,

    Flux_R=<q2^g,γ2W1^h>−<γ1W2^g,q1^h>.       (3.1)

Both expressions integrate the same whole-space H1 volume form; there is no assertion U1=U2 on hidden bounded common-fluid components. All original wall sources remain.

The normalized incoming/outgoing coefficients are

    Uj^g(rθ)=(-2πi/k) exp(ikr) Sjg(θ)/r
               +(2πi/k) exp(-ikr)g(-θ)/r+O(r^-2).

Consequently

    lim Flux_R=(8π²i/k)(<S2g,S1h>−<g,h>)
              =−<S1*(F2−F1)g,h>,              (3.2)

where S1*S1=I is used. Thus

    <Kg,h>=<γ1W2^g,q1^h>−<q2^g,γ2W1^h>.     (3.3)

This also follows from the full complex polarization formula for any sesquilinear b, linear first: b(g,h)=1/4 Σ_(m=0)^3 i^m b(g+i^m h,g+i^m h). Hermiticity is not required. Replacing the complete quadratic value by its real part would lose the non-Hermitian information.

Smooth unit-mass caps gε→δd give Hgε→p_d=exp(ikx·d) in all compact smooth norms. Exterior response continuity and the global H1 extension give convergence in the stated trace norms. The smooth far-field kernels give K gε→Kδd. Therefore (3.3) holds with g=δd and every smooth h. No norm is assigned to δd in angular L2.

Since S1 is unitary and the difference far field is a smooth function, B_d≡0 is equivalent to (F2−F1)δd=0. This equivalence is an audited interface, not the new constraint sought by C088.

## 4. Actual normal Cauchy data: exact test and collapse

Let Φk(x)=exp(ik|x|)/(4π|x|), so LΦk=−δ with L=Δ+k². Write Sj^lay t=∫Γj Φk(x−y)t(y)dS_y; the superscript distinguishes this layer from the scattering operator Sj.

For the actual source qj^d,

    Wj^d=p_d−Sj^lay qj^d on all of R3.          (4.1)

Proof: both sides have distributional Helmholtz source qjδΓj. Their difference is an entire weak homogeneous solution. Outside a containing sphere it is outgoing because the p terms cancel and both scattered/layer fields are outgoing. Elliptic regularity and the whole-space outgoing uniqueness argument force the difference to zero.

In its own material, (4.1) gives the full interior relation

    Sj^lay qj^d=p_d in Dj.                      (4.2)

It includes its complete one-sided normal Cauchy relation. The standard jumps are γ+Sj^lay t=γ−Sj^lay t and ∂ν+Sj^lay t−∂ν−Sj^lay t=−t. Thus the actual exterior derivative identity is

    qj^d=∂νj p_d−∂νj+ Sj^lay qj^d.              (4.3)

Equation (4.3) follows by differentiating (4.1); it is not an independent positivity condition.

For completeness, the general joint source lift suggested by R2 is

    V_(f,t)=−S2^lay t+P1(f+γ1 S2^lay t),        (4.4)

where P1 is the outgoing exterior Dirichlet solution operator on G1. A single layer of H−1/2 density belongs to H1_loc globally, so all traces in (4.4) exist on Γ1, regardless of intersections. Within G1, LV=tδΓ2 as a distribution and γ1V=f. A whole-space Green calculation, or smooth-density approximation, yields

    B_(f,t)(h)=<S1* V_(f,t)^∞,h>.               (4.5)

This formula requires no generalized normal derivative of V at a source/wall intersection. It is therefore safer than attempting to split the source along arbitrary wall subsets.

Now insert the actual pair f=γ1W2^d and t=q2^d. Equation (4.1) gives

    f+γ1 S2^lay q2^d=γ1 p_d.

Exterior uniqueness gives P1γ1 p_d=−s1^d. Hence

    V_(f,q2^d)=−S2^lay q2^d−s1^d
             =W2^d−U1^d in G1.                (4.6)

Thus adding the full actual normal-Cauchy identities to the joint-annihilator representation returns exactly the original physical difference. It does not itself rule out its compact support. This is the attempted consequence beyond merely writing B_d=0, and its precise failure point. Earlier canonical memory already records the corresponding source-density calibration obstruction; no originality is claimed for the collapse.

## 5. A sharper arbitrary-pair resonance transfer test

This section distinguishes three different objects: an actual q2, an arbitrary representation density, and an obstacle-interior Dirichlet eigentrace. They are not interchangeable.

Let

    E2={φ∈H1_0(D2):Lφ=0 in D2}.

Since the original material boundary is smooth, each φ is smooth to every material wall. Set ρ=∂ν2φ, and let Z equal φ in D2 and zero outside. Then Z∈H1(R3) has compact support, and Green gives

    LZ=−ρδΓ2.                                 (5.1)

Therefore S2^layρ=Z by whole-space outgoing uniqueness. For every smooth h, symmetry of the weak Helmholtz form, using compact support of Z, gives

    −<ρ,γ2 W1^h>=<γ1 Z,q1^h>.                  (5.2)

In particular

    B_(−γ1Z,ρ)(h)=0 for every h.               (5.3)

The cross-wall first component is indispensable in general. The correct conclusion is not that (0,ρ) always annihilates the joint traces.

### Density needed for the exact converse

The span/range of the actual q1^h, h smooth, is dense in H−1/2(Γ1) at every k>0, including material Dirichlet eigenvalues. To prove this, suppose f∈H1/2(Γ1) annihilates every q1^h and let v=P1f. Green on G1 between the outgoing v and U1^h gives

    lim∫_(∂B_R)(∂rv conjugate(U1^h)−v∂r conjugate(U1^h))=−<f,q1^h>.

The outgoing coefficient v∞/(4π) paired with (−2πi/k)S1h gives exactly −<v∞,S1h> on the left; the mixed incoming term cancels. Thus <S1*v∞,h>=<f,q1^h>=0. Unitarity implies v∞=0. Rellich, connectedness, and the trace then give v=0 and f=0. Hahn–Banach identifies the closure as the whole H−1/2 space. There is no interior Dirichlet inversion in this argument.

Combining this density with (5.2),

    B_(0,ρ)≡0  if and only if  γ1Z=0.          (5.4)

So, within the particular finite-dimensional family of obstacle-interior eigentraces, the part invisible with the first component held fixed is exactly

    {∂ν2φ: φ∈E2 and γ1(φ extended by zero)=0}.  (5.5)

No finite-dimensionality claim about the full joint annihilator is made. E2 is the eigenfunction space inside the material D2; it is distinct from the shell resonance space E in C087 REQ3.

The statement remains valid for touching and infinitely intersecting boundaries because γ1Z is the trace of a global H1 function. An arbitrary density cannot be moved through an intersection by declaring its contribution invisible merely because its exterior single layer vanishes.

## 6. Exact hostile tests, including the original plane

### 6.1 A material resonance that the joint pairing does detect

Take D1=B_a(0), D2=B_b(0), with a=π/(2k), b=π/k. Let φ(r)=j0(kr)=sin(kr)/(kr) in D2. It belongs to E2; ρ=φ'(b)=−k/π is a nonzero constant. The added layer S2^layρ is zero in the whole exterior of D2.

Use the actual coefficient-one plane as the test incidence h=δd, by the cap passage. The spherical mean of U_a^d is

    e^(−ika) sin(k(r−a))/(kr).

This follows by averaging the exact incident plane over rotations, whose mean is j0(kr), and solving the radial outgoing Dirichlet problem; no finite-mode truncation is used. Consequently the mean of q1^d on Γ1 is e^(−ika)/a. Since Z is constant on Γ1,

    <γ1Z,q1^d>=4π a j0(ka)e^(ika)=4πi/k.

Thus

    B_(0,ρ)(δd)=4πi/k ≠0,                    (6.1)

while B_(−γ1Z,ρ)≡0. Adding ρ to the actual q2 preserves every exterior field and the single-layer boundary Dirichlet equation, but holding the physical first component fixed changes the joint pairing by the nonzero quantity (6.1). The modified density is not the physical normal derivative. These are two genuine admissible obstacles and the genuine original test plane, but they are not asserted to have equal scattering data.

### 6.2 A material resonance invisible to every joint test

Now let a=π/k and b=2π/k, keeping φ(r)=j0(kr). Then φ vanishes on both Γ1 and Γ2, and ρ=φ'(b)=k/(2π)≠0. Equation (5.4) gives

    B_(0,ρ)(h)=0 for every smooth h.            (6.2)

Thus even the complete joint family, with the first component fixed, can fail to distinguish q2 from q2+ρ as representation densities. The full actual condition (4.2) distinguishes them, since the latter has S2^lay(q2+ρ)=p_d+φ in D2. Restoring the actual normal density is a representation repair; it does not change the exterior field or prove a geometric inequality. This is an exact hostile example against universal joint-test identification of physical normal data.

### 6.3 Diagonal calibration

If D1=D2=D, then γ2W1^h=0 on the entire wall. Thus T12h=(q^h,0), and the density lemma gives Ann(T12)={0}×H−1/2(Γ). The actual first component is zero and every actual q2 is compatible with B_d=0. It need not be zero. Any proposed positivity argument that forces q2=0 in this situation is false.

### 6.4 Actual shell resonance under the required auxiliary illumination

For concentric a>0, b=a+π/k and h0=1/√(4π), the actual total field is

    U_a^(h0)(r)=√(4π)e^(−ika) sin(k(r−a))/(kr).

The actual shell field is nonzero, has zero values at a and b, and q_b^(h0)=√(4π)e^(−ikb)/b=∂rU_a^(h0)(b) is nonzero. In G1 the actual difference V=W2−U1 equals −U1 on the shell and zero outside b. Its source lift, full normal relations, and every B(h) all remain compatible. This is the C087 auxiliary Herglotz resonance, explicitly not a plane-wave counterpair.

### 6.5 Genuine crossing and touching checks

For the crossing pair D2=B_(π/k)(0), D1=B_(π/(2k))((π/k)e1), φ=j0(kr) is positive on an open part of Γ1 lying inside D2 and Z is zero on the open part outside. Therefore γ1Z≠0, and (5.4) proves that some actual smooth Herglotz test detects (0,ρ). This conclusion is exact, with no numerical source fit. It does not say that a specified single plane detects it.

If instead these two balls are externally tangent, γ1Z=0 and every joint test is blind to the interior eigentrace. Internally tangent balls have a nonzero cross trace on their interior portion and are detected by some test. Tangency therefore does not have one uniform resonance effect; the global trace gives the correct distinction.

## 7. Dependencies, terminal effect and first real gap

The derivations use only the exact original geometry, complete original wall traces, C087's fully stated exterior foundations, weak Green identities, whole-space zero extensions, basic spherical averaging, and the elementary radial l=0 solution. R2's lift was independently checked here; no R2 verdict is a premise. Actual native theorem searches were performed, but their returns did not supply a carrying theorem and no retrieved result was imported.

The mixed formula and the density lemma are classical interface results. The cross-wall resonance transfer calculation gives a precise audit of one proposed source-normal mechanism. Its novelty is not claimed without a literature/history comparison. It rules out the unjustified step that all obstacle-interior resonance densities are invisible to the joint pairing, and also rules out the opposite unjustified step that the full joint pairing always identifies the physical normal density. Neither result excludes a distinct original same-data pair.

The first real unproved arrow is exactly:

    For every distinct admissible D1,D2, the actual coefficient-one plane pair
    (γ1W2^d,q2^d), with its full interior relation S2^layq2^d=p_d,
    cannot lie in Ann(T12).

No positivity, phase inequality, or physical construction closing that arrow has been established here. The source lift of the actual pair is exactly the original difference, and the full Cauchy correction alone gives no new static exclusion. A follow-up should seek a genuinely incident-specific obstruction or a genuine smooth physical construction, rather than re-registering (3.3), (4.6) or (5.5) as original progress.

## 8. Reproduction

Read sections2–3 to check the arbitrary-contact trace convention and flux constants; verify (5.2) from the two retained wall sources; use the outgoing Dirichlet lift to check density; and check the exact radial arithmetic in `exact_tests_stdlib.py` and its saved log. The script uses only the installed interpreter and standard-library rational/complex-pair arithmetic. It does not solve the original inverse problem or claim a numerical certificate.
