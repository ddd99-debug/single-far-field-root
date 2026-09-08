# Hostile scope and algebra audit

RH_MODE=RETHLAS_ONLY. Author-side checks, not independent verification.
The frozen statement.md and blueprint.md were not changed while this
supplement was written. No original physical pair is constructed.

1. **Disconnected obstacle or boundary.** No connected-D hypothesis is
   used. Let D be a bounded regular smooth open obstacle, possibly a
   finite disjoint union, whose full exterior G=R^3\closure(D) is
   connected. All Green identities are applied to B_R\closure(D).
   Its inner boundary is the entire boundary of D with the appropriate
   orientation on every component. The Dirichlet total traces vanish
   on every component, so each component's boundary form vanishes;
   their sum does too. The representation formula integrates over the
   entire boundary and has the same property. Thus the proof of
   Colton Lemma3.3 gives exactly
   2*pi*((Fg,h)-(g,Fh))=i*k*(Fg,Fh) for this class, and the reciprocity
   argument and proof of normality are unchanged. Even if a convention
   in the source uses 'domain' for a connected set, this is a direct
   extension of its read proof, not an imported connected-D assumption.
   The proof uses connected exterior for uniqueness/continuation only.
   Smooth compact embedded boundaries have finitely many connected
   components: a finite subcover by connected boundary charts proves
   this. There is no unexamined infinite boundary sum.

2. **Cavities.** If removing D leaves a bounded cavity, the full exterior
   is disconnected and the original admissibility condition fails.
   The proof does not silently identify only the unbounded component
   with the prescribed full connected exterior. The identities are
   applied exactly on the original connected exterior.

3. **Empty obstacle.** It gives F=0, S=I, a=0, g=delta_-d and q=p_-d.
   The physical conjugate identity and two-cycle remain valid. The
   abstract countertest's explicit common column is nonzero, but the
   physical part does not assume that. Distinctness of d and -d still
   gives a two-dimensional distributional span.

4. **Interior eigenvalues.** Exterior real-frequency scattering
   uniqueness follows from flux and Rellich; no interior eigenvalue
   exclusion enters. Physical F need not be injective. Injectivity
   of the auxiliary operators is proved directly and is an extra
   property of those operators, not an assumption imposed on obstacles.

5. **Anti-linearity sign.** J(i*a)=-i*Ja. Consequently JSJ=S*,
   g=delta_-d-i*alpha*Ja and the incident q has a minus sign. Missing
   this conjugation would reverse the cancellation of incoming waves.

6. **Incoming/outgoing cancellation.** H[rho] has outgoing coefficient
   rho/(i*alpha) and incoming coefficient -rho(-theta)/(i*alpha).
   Thus conjugate(u^s)+i*alpha*H[Ja] has incoming coefficient zero
   and outgoing coefficient Ja. The derivative expansion supplies
   Sommerfeld, not just a leading far-field mnemonic.

7. **Dirac inputs.** Plane waves are generalized densities, not L^2
   vectors. The identities extend because the residual operator
   kernel is smooth and vanishes on all L^2 inputs. The singular
   supports at d and -d cannot be canceled by the smooth Ja term.

8. **Iteration scope.** Known Sf=w does not give S w. It gives
   S* w=f, and reciprocity transforms this into S(Jw)=Jf.
   Applying that operation twice returns the first input. The proof
   asserts exact closure of these stated operations only. It does
   not classify every deduction possible from obstacle realizability.

9. **False opposite-column deduction.** The exact equation is
   F delta_-d-i*alpha*F(Ja)=Ja. Dropping its unknown smooth-density
   response is unsupported. The explicit pair disproves that the
   opposite column follows from the listed abstract operator axioms.

10. **Point evaluation and the J-fixed basis.** The coefficient of
    delta_d along psi_j is conjugate(psi_j(d)). Since
    psi_1(d)=-i/sqrt(4*pi), the coordinate is +i/sqrt(4*pi).
    At -d it is -i/sqrt(4*pi). This sign is essential for the block
    construction to test the actual opposed incidence directions.

11. **Unitary block and injectivity.** The exact executable uses only
    rational real and imaginary parts. All ten checks passed;
    det(iP-I)=-2+2i and det(iQ-I)=2/3+2i/3. The difference has rank
    one and kills v but not conjugate(v). The raw output is saved.
    No floating-point eigenvalue test is used.

12. **Infinite tail and analyticity.** Finite-rank examples alone
    would fail injectivity on L^2. Every omitted harmonic is therefore
    assigned a nonzero phase, tending super-exponentially to zero.
    The explicit Legendre bound proves complex locally uniform
    convergence of the kernel, while nonzero spectral coefficients
    prove injectivity and dense range. The two properties are proved
    separately rather than inferred from compactness.

13. **Physical realization gap.** An analytic reciprocal kernel and
    exact full operator optical identities do not certify scattering
    from an obstacle. The construction makes no claim to satisfy a
    common spatial boundary realization or a whole-boundary Dirichlet
    condition. Its common-input equality hyperplane has codimension
    one; it refutes forced dense equality, but it is not a counterexample
    to the original problem.

First unsupported implication in the proposed iteration route:
knowing one direct pair Sf=w would allow applying S to w as another
known direct pair. The corrected unitary operation supplies S* w=f.
The complete abstract countertest shows that full listed operator
properties do not repair this implication to obtain the opposite
column or a dense common incident family.

Terminal verdict: CHECKPOINT
