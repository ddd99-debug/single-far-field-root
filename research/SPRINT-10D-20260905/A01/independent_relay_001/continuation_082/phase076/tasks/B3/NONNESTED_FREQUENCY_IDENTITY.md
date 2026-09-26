# Nonnested frequency matching: signed masses, hidden pockets, and a physical symmetry test

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE bounded author support. This is an author derivation, not a verifier verdict. Original alternatives A/B remain unresolved. No new physical equal-data pair is asserted.

## Exact statement and dependency boundary

Fix the original k>0 and d. Let D1,D2 be original admissible smooth obstacles. Write Uj(x,κ)=exp(iκ d·x)+sj(x,κ), and use the normalization sj(rω,κ)=exp(iκr)Fj(ω,κ)/r+O(r^-2). Assume the full original data coincide at κ=k. Let E be the unbounded component of G1∩G2, Ωj=Gj\closure(E), and H=(G1∩G2)\closure(E). Set

    F=F1(·,k)=F2(·,k),
    A=∂κ(F1−F2)(·,k),
    Mj=∫Ωj |Uj(x,k)|² dx.

The only additional regularity premise in this selected lemma is that the actual solutions are differentiable in κ at k in C² on compact exterior sets and C¹ up to each original wall, and their fixed-sphere Cauchy data are differentiable. This is the usual frequency regularity of the direct problem, but this file DOES NOT silently import a historical proof of it. A lead submission may attach its independently established direct-problem frequency-regularity lemma. This premise is about actual physical solutions, not independently chosen Cauchy data or loads.

Dependencies actually used: original-wall smooth regularity, outgoing representation on a sphere, exterior direct uniqueness, and Rellich continuation on E, with the exact statements and proofs in phase_075/tasks/B4/CARRYING_FOUNDATIONS.md. No regularity of ∂Ωj or ∂H is required. No integration over those boundaries is used.

Under these hypotheses the exact complex identity is

    4π A(d) − 2ik ∫S² A(ω) conjugate(F(ω)) dω
       = 2k (M1−M2).                                      (1)

Its right-hand side is real. Its imaginary part is the differentiated optical-theorem constraint; the real part is a SIGNED mass identity.

Writing B1=D2\closure(D1), B2=D1\closure(D2), one has exactly, up to null original walls,

    M1−M2 = ∫B1 |U1|² − ∫B2 |U2|²
              + ∫H (|U1|²−|U2|²).                       (2)

In particular, the hidden-pocket term cannot be removed merely from equality of data on E.

## Proof of the full exterior identity

Put Vj=∂κUj(·,k). Differentiating the actual PDE and original fixed Dirichlet wall gives

    (Δ+k²)Vj=−2k Uj in Gj,       Vj=0 on ∂Dj.             (3)

Rellich and analytic continuation give U1=U2=:U on E at the coincidence frequency. Thus W=V1−V2 solves the HOMOGENEOUS equation in E. It is outgoing, despite the fact that each Vj by itself is not a standard outgoing field. To see the important distinction rigorously, choose a sphere enclosing both obstacles and differentiate the outgoing fixed-sphere representation of s1−s2. At κ=k, its value and normal derivative on that sphere both vanish. Terms obtained by differentiating the kernel are therefore zero. The remaining differentiated representation uses the ordinary outgoing kernel at k, with Cauchy data W and ∂rW. Hence W is outgoing and its far field is A. Equivalently, the otherwise nondecaying derivative term i exp(ikr)(F1−F2) cancels EXACTLY at coincidence. It must not be discarded away from coincidence.

For R enclosing both obstacles, Green's identity applied only on the smooth ORIGINAL truncated exterior Gj∩BR gives

    ∫SR [conjugate(Uj) ∂rVj − Vj ∂r conjugate(Uj)]
       = −2k ∫Gj∩BR |Uj|².                              (4)

Both inner-wall terms vanish because both Uj and Vj are zero there. This retains every original physical wall; it does not treat a restricted eigenfield as the field of a separate obstacle.

Subtract the j=2 identity from j=1. The common exterior integrals cancel because U1=U2 there; the complement is exactly Ω1 and Ω2. Consequently

    ∫SR [conjugate(U) ∂rW − W ∂r conjugate(U)]
       = −2k(M1−M2).                                    (5)

The right side is independent of R and finite. Boundedness of Ωj follows because E contains the exterior of an enclosing ball.

Split U=p+s, where p=exp(ik d·x) and s has far field F. For the incident term the exact fixed-sphere far-field representation of W gives

    ∫SR [conjugate(p) ∂rW − W ∂r conjugate(p)]
       = −4π A(d).                                      (6)

The sign is checkable with W(x)=exp(ik|x|)/(4π|x|), whose distributional Helmholtz source is −δ0: the left side is −1 and its far field is 1/(4π).

For the outgoing/outgoing-conjugate term, the usual differentiated outgoing expansion gives

    limR→∞ ∫SR [conjugate(s) ∂rW − W ∂r conjugate(s)]
       = 2ik ∫S² A conjugate(F).                         (7)

Substitution of (6) and (7) into (5) proves (1). No pure-plane contribution, old-wall source, or interference term has been deleted.

## Why the hidden-pocket term is real data, not a removable overlap

Away from the measure-zero original walls, Ω1 partitions into B1 and H, while Ω2 partitions into B2 and H. This proves (2). The two fields on H are individually defined, but equality on E does not imply equality on H: H consists precisely of other connected components of the common exterior. Continuation may only be invoked on a connected domain where both fields are defined.

If Z=U1−U2 on H, the hidden contribution is

    |U1|²−|U2|² = |Z|² + 2 Re(Z conjugate(U2)).            (8)

Thus replacing it by ∫H|Z|² omits an interference term. Formula (8) is an algebraic identity, not an assertion that any chosen Z is physically realizable. We do not assert that an actual equal-data pair with cancellation exists.

For nested D1⊂D2, E=G2, Ω2 is empty, and Ω1=D2\closure(D1). If D1≠D2, this set contains an open ball; unique continuation prevents U1 from vanishing identically there, so M1>0. Equation (1) then forces A≠0. In the nonnested case the right side has no positivity supplied by this calculation.

## Exact hostile test using actual reflection covariance

Let T be a linear orthogonal reflection with T²=I and Td=d. For ANY original admissible D put D1=D and D2=TD. These remain original physical obstacles, and no auxiliary incidence or complex loading is introduced. For every κ>0, direct uniqueness gives

    U2(x,κ)=U1(Tx,κ),
    F2(ω,κ)=F1(Tω,κ).                                   (9)

Indeed the pulled-back field solves the same Helmholtz equation, vanishes on the full reflected wall, has coefficient-one incident exp(iκ d·x) because Td=d, and has outgoing scattered part.

Now perform the hostile test CONDITIONALLY at any hypothetical equal-data frequency. Equality would imply F(Tω)=F(ω). The actual derivative difference satisfies

    A(Tω)=−A(ω).                                         (10)

Because Td=d, A(d)=0. Change variables ω↦Tω in the integral to obtain ∫A conjugate(F)=−∫A conjugate(F)=0. The WHOLE left side of (1) is therefore zero.

The geometry supplies the identical cancellation independently: T preserves E and maps Ω1 onto Ω2. Equation (9), followed by change of variables, gives M1=M2. If D and TD were distinct and had equal data, both defect masses would be positive by the arbitrary-pair defect argument and the symmetry. Thus (1) becomes 0=0 even if A is nonzero. Any nonzero frequency-separation signal lies in the reflection-odd observation channels; the scalar functional in (1) is blind to it.

This is an exact physical-covariance test of an attempted implication, not a constructed equal-data pair. In particular it does not assert that a nonsymmetric obstacle actually has a symmetric single-incidence far field. Proving or disproving that possibility is a separate global inverse problem. It does show that the scalar signed-mass formula by itself cannot exclude that candidate sector, because all its terms cancel for structural reasons.

An explicit legal geometry on which to implement a further physical test is, in normalized coordinates with d=e3 and T(x1,x2,x3)=(−x1,x2,x3),

    D = B_(1/2)((2,0,0)) ∪ B_(7/10)((0,0,4)),
    TD = B_(1/2)((−2,0,0)) ∪ B_(7/10)((0,0,4)).           (11)

The balls are disjoint, boundaries are smooth, exteriors connected, and D≠TD. No far-field equality is claimed for (11). For the original prescribed k,d, rotate e3 to d and divide all lengths by k; the coefficient-one plane is unchanged under this coordinate normalization. This is a concrete next test geometry, not a counterexample or numerical evidence of one.

## Separate-defect repair and its limitation

Failure of positivity of M1−M2 does NOT refute an arbitrary-pair frequency transversality proof. If A=0, outgoing uniqueness gives W=0 in E. The two derivative fields then match there as well. On any nonempty canonical defect Ωj, the original-wall and other exposed-wall trace argument gives Vj=0 on its whole boundary. With the same Lipschitz zero-extension and distance-cutoff method as the carrying rough-defect theorem, Vj belongs to H01(Ωj); Uj already belongs to H01(Ωj). Testing (3) against conjugate(Uj) and testing the homogeneous Uj equation against conjugate(Vj) gives 2k∫Ωj|Uj|²=0, contradiction.

This paragraph is a repair outline identifying the correct positive object; a complete submission must explicitly carry the derivative up-to-wall and zero-extension facts needed for the H01 statement. I have not promoted it as a independently completed theorem in this lane. The lead's separate A3 argument may supply that proof. Even if A≠0 is fully proved, it establishes an isolated-in-frequency crossing and does not rule out equality at the frozen k. The scalar mass identity adds no contradiction at that point.

## First open arrow and terminal effect

First open arrow: obtain a sign-definite or otherwise incompatible constraint on the FULL physical frequency-derivative difference A, beyond the scalar functional (1), that would forbid an equal-data crossing at the fixed k for arbitrary original obstacles.

No second complete zero wall or bounded global physical zero-free component has been realized. No original uniqueness theorem has been proved. The contribution is a complete signed comparison identity with all hidden-pocket terms retained and an exact admissible-symmetry test showing why the nested scalar positivity argument cannot be extended by dropping those terms.

## Reproducibility

Equations (3)–(7) reconstruct the identity from the original PDE using only integrations on original smooth walls and enclosing spheres. Equations (9)–(10) reconstruct the hostile test directly from physical covariance. No numerical computation, model consensus, or historical verifier verdict is used as evidence for (1), (2), or the symmetry test. Native theorem retrieval returned unrelated integral identities; none was imported. No verifier was called by this bounded author lane.
