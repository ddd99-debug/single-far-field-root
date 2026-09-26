# C085 independent physics review: initial judgment

RH_MODE=RETHLAS_ONLY. Exposure=HISTORY_AWARE. Role=NONAUTHOR PHYSICS REVIEWER.
Required model gpt-6-astra/ultra; effective backend identity UNVERIFIED.
Written before reading any selected C085 author proof. Read order: phase079 COMMON_INPUT, the full terminal_stage_20260926e USER_ATTACHMENT, native memory initialization, original data/c018_original/C018_NATIVE_LEAD_001.md, local skill instructions. This is not pristine blindness. No verifier call or original-theorem conclusion is made here.

## Initial mathematical judgment

The main risk in a background Green/single-layer formulation is confusing an externally correct representation with a physically identified surface density. Even complete exterior Cauchy data do not identify the density at interior Dirichlet resonances. The exact sphere test below keeps the coefficient-one prescribed incident plane wave and any disjoint retained background; it changes only an unphysical density representation. It is a hostile test of a proposed implication, not an admissible nonunique obstacle pair.

## Exact hostile test: density ambiguity survives full exterior Cauchy matching

Fix the original k>0 and set a=pi/k, A=B_a(0). Let

    h(r)=sin(kr)/r for r>0, h(0)=k,
    rho=partial_nu h|_(r=a)=-k/a,
    Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|), (Delta+k^2)Phi=-delta.

Then h is smooth at the origin, (Delta+k^2)h=0 in A and h=0 on partial A. Its zero extension H=1_A h has

    (Delta+k^2)H=-rho dS_(partial A).

The minus sign follows directly from integration by parts with the outward normal of A. The outgoing single-layer potential S_A rho has the same source and equals H. This can also be checked without a uniqueness theorem from the exact shell formula

    S_A 1(r) = a exp(ika) sin(kr)/(kr), 0<=r<a,
    S_A 1(r) = a^2 sin(ka)/(ka) exp(ikr)/r, r>a.

Multiplication by rho=-k/a and exp(ika)=-1 gives S_A rho=h inside and zero outside, with zero trace on the sphere.

Let C be any admissible retained material disjoint from closure A such that A union C is admissible. Let Phi_C be the full outgoing Dirichlet Green function for G_C, and S_A^C its layer. Since S_A rho vanishes identically on a neighborhood of C, its background scattering correction is zero by exterior Dirichlet uniqueness. Hence S_A^C rho=H in G_C as well.

Let q_phys denote the actual outward normal derivative on partial A for the prescribed plane-wave scattering problem on A union C. The exact physical representation is U=U_C-S_A^C q_phys in G_(A union C). For every c in C,

    q_c=q_phys+c rho

satisfies the same complete first-kind equation gamma S_A^C q_c=gamma U_C. Moreover, U_C-S_A^C q_c=U in the whole physical exterior. Thus all values and all same-normal derivatives on every external enclosing surface agree. But partial_nu U=q_phys, which differs from q_c for c!=0.

**Refuted intermediate implication:** first-kind boundary equation plus complete outer Cauchy agreement implies that the density is the physical normal derivative.

**Available repair:** explicitly impose q=partial_nu^+(U_C-S_A^C q), or impose U_C-S_A^C q=0 throughout every active solid interior in the background domain. The first condition uses the jump relation to eliminate the resonant interior eigencomponent. The repair recovers the correct physical formulation; it provides no uniqueness of obstacle geometry by itself.

## Clarification after coordination, 12:54 UTC

Root and R4 independently emphasized a distinction that is essential to the review. The density counterexample above does **not** show that complete first-kind boundary equations are insufficient for physical geometry realization. If A union C is a legal obstacle and g satisfies the complete equation gamma_(partial A) S_A^C g=gamma U_C, then v=U_C-S_A^C g solves Helmholtz in the entire physical exterior, vanishes on every A and C wall, and v-p is outgoing. Exterior uniqueness identifies v with the actual total field. Thus two distinct legal geometries satisfying their complete equations and exact exterior equality already form an original counterpair. No further density-identification condition is needed for that conclusion.

What fails is using g in a formula that specifically requires the actual normal derivative. Writing v also on the solid interior (which lies in G_C), the actual density is

    q_phys = g + partial_nu(v|_A).

Indeed the single-layer jump gives partial_nu v^+ - partial_nu v^- = g. The added term is the interior eigenfield correction because v|_A solves homogeneous Helmholtz with zero boundary trace. This fixes pressure or physical-source formulas and removes the gauge; it is not an additional geometric obstruction once all boundary equations were already solved. The sphere test attacks only the unsupported passage from an externally correct layer density to an actual normal-response density, and any positivity claim built on that passage.

## Further hostile checks reserved for the selected proof

1. **Distribution sign.** For the exterior total field U and its zero extension W across the solid, (Delta+k^2)W=+q dS with q measured in the obstacle outward normal. Interior zero extension of a Dirichlet eigenfunction instead gives minus its interior outward normal derivative. These signs cannot be interchanged. The source for W2-W1 is q2 dS2-q1 dS1 with individually declared normals.

2. **Coincident walls.** Cancellation on a common geometric surface requires equality of the actual scalar source coefficients, not equality of derivatives under an unspecified normal convention. Opposite occupied sides reverse a common-coordinate normal. Equality on the unbounded common fluid gives cancellation only where that equality actually reaches the relevant wall; it does not reach a disconnected hidden common fluid component automatically.

3. **Hidden fluid.** Both fields solve the Helmholtz equation on every common-fluid component, but unique continuation from the unbounded component E does not cross an intervening actual wall. The difference on a hidden component H carries its actual value and normal traces at every interface. Subtracting fields or filling a component does not delete these data.

4. **Artificial enclosure.** If a compactly supported difference field w vanishes in a collar of an enclosing Sigma, both Cauchy traces vanish there. The equation inside Sigma remains (Delta+k^2)w=zeta, including all actual wall sources. Reclassifying it as a homogeneous Dirichlet eigenfield is false unless zeta has first been proved zero.

5. **Energy signs.** The Helmholtz energy integral |grad v|^2-k^2|v|^2 has no unconditional positive sign. Its vanishing for the explicit h above is exact. The total field is not outgoing; only the scattered field is. Radiation estimates must be applied to a genuinely outgoing difference or scattered component.

6. **Background.** U_C is fixed by the same coefficient-one plane wave and all retained C. Treating U_C as an adjustable loading, deleting C, or replacing Phi_C by Phi without a proved correction changes the physical problem. The resonance test persists even with arbitrary retained C.

7. **Fixed plane wave.** The local zero-wall model U=exp(ikz)-exp(-ikz)=2i sin(kz) solves Helmholtz and has complete zero planes, but its designated scattered part -exp(-ikz) is not outgoing. It cannot establish physical wall realizability. A global incident coefficient and radiation check must occur after any local Cauchy or analytic continuation construction.

## Literature grounding and limits

Native theorem search was called on the resonance/density implication. The useful related hit was Barnett--Hassell, *Fast computation of high frequency Dirichlet eigenmodes via the spectral flow of the interior Neumann-to-Dirichlet map*, paper_id=arXiv:1112.5665, theorem_id=Lemma B.1, arXiv_id=1112.5665. The downloaded primary PDF and extracted text are alongside this file. Its Lemma B.1 states that a positive k is a Dirichlet eigenfrequency iff (1/2-D*(k)) has nontrivial nullspace, and this nullspace is exactly the normal derivatives of interior Dirichlet eigenfunctions. Definitions (29)--(33) and the lemma's proof description were read; the paper flags sign-convention differences. This is a related boundary-operator assertion, not a single-layer density-identification theorem, and is not used as a black box here. The sphere calculation above is self-contained. The article only gives a proof sketch via jump relations and exterior Neumann uniqueness at this point.

## Scope and first open arrow

The diagnostic refutes only a density-identification shortcut. It neither constructs a non-diagonal physical obstacle pair nor excludes all such pairs. After the density repair, the first open physical arrow is: two distinct legal whole-wall geometries with their actual fixed-plane-wave densities and the same full exterior field cannot coexist. A selected author proof is still required for review.

## Reproducibility

Check the shell formula by angular integration of Phi over partial B_a, then substitute a=pi/k and rho=-k/a. Check both distribution signs by integrating against a compactly supported smooth test function. No floating-point equality or sampled far field is used as proof.

Terminal verdict: CHECKPOINT
