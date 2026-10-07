# B1 complementary physical review: final frozen phase and fixed-geometry V2

Terminal verdict: CHECKPOINT. The complete frozen phase packet and fixed-geometry V2 were independently reconstructed. The actual finite-basis scope gap found in V1 is repaired in V2. No further substantive gap was identified in the author core theorem, boundary formulas, phase recovery or source identities. The translated-ball hostile specialization supplied by this reviewer is explicitly separated below and requires a different nonauthor reviewer; this report does not independently certify its own contribution. Original inverse uniqueness remains UNRESOLVED.

## Inputs and role

This is a nonauthor analytical review. Full PHASE_SENSITIVE_RETURN.md, FIXED_GEOMETRY_RETURN.md and the underlying PROOF.md were read. B2 V2 is an already independently reviewed dependency; it was not re-audited here. B1_PHASE_INPUT_BINDING.json records every exact binding and B1_PHASE_FROZEN_INPUT/ preserves the original files.

Phase packet SHA256: 1afba1efad081c7fb75b1087d55f9710c9326c86d3c357f3c16db151f71421fc.

Current FIXED_GEOMETRY_RETURN_V2.md SHA256: f847ebfa4546315a3a05ae2ffaba4e1e5206c184086c90d7b23e03c68394c9f9.

First-reviewed fixed-geometry bytes SHA256: 580e7b49996d1fea70cae5a67f0579c5356ae5fb45213c2b0b144568de4d4749, now preserved by the author as FIXED_GEOMETRY_RETURN_V1.md and by this reviewer in the initial immutable freeze.

Underlying convention proof SHA256: 8d65532072a85b45b1fae943b037c5001abc4c99752af9c4cd932225ffd984e2.

The actual exposure includes my prior independent physical source tests and A2/B2 reviews. I read no complete strategy report for this review. The lead subsequently notified me of the same finite-basis scope issue independently found below. No verifier, descendant, new model session, author-file change or original-target promotion is part of this audit.

## 1. Operator order and genuine outgoingness

For T_b=b dot grad-ik(b dot d), T_b p=0. Therefore R_a T_b U=R_a T_b s on the same true exterior. Euclidean rotations commute with the Laplacian because their coefficient matrix is skew, and T_b has constant coefficients. Both therefore commute with Delta+k^2. A rotation vector X=a cross x is tangent to every origin-centered sphere. Applying it to the differentiated outgoing expansion leaves an outgoing expansion with angular derivative R_a^S on the leading coefficient. No linear growth in r remains from X because X dot theta=0.

Thus the stated leading term is ik R_a^S(m_b f), with m_b=b dot(theta-d). Reversing the order would generally fail: [T_b,R_a]=(a cross b) dot grad, so T_b R_a p=ik[(a cross b) dot d]p, whereas R_a T_b p=0. This explicitly tests the crucial composition order; the packet uses the correct order throughout.

## 2. Full surface Hessian data

For an arbitrary outgoing Helmholtz w with wall data F=w|Gamma and G=partial_nu w, grad w=nu G+grad_Gamma F. Differentiating R_a w=X dot grad w in the normal direction gives

    partial_nu(R_a w)=(a cross nu) dot grad w+Hess(w)(nu,X).

The normal-normal Hessian is -HG-Delta_Gamma F-k^2 F. For each tangent t, differentiating G=nu dot grad w tangentially gives

    Hess(w)(nu,t)=t dot grad_Gamma G-S(t) dot grad_Gamma F,

where S(t)=partial_t nu. Since a cross nu is tangent, these give exactly PHASE (2.2), including -S(X_T) and the mean-curvature term. They require only exterior smooth traces, not extension through a solid. The input F_b,G_b is the already checked full plane-annihilator Cauchy pair. B2 ensures the same pair for every auxiliary component-level return w_lambda, because w_lambda/p is constant tangentially on each complete material boundary. Unequal levels do not invalidate these traces.

## 3. Mixed flux constants, current and actual translation test

The outgoing Hermitian identity is B_Gamma(u,v)=k integral conjugate(u_infinity)v_infinity. Substituting u_infinity=ik m_e f and v_infinity=ik R_a^S(m_b f) gives k^3, with a positive sign. This confirms PHASE (1.2) and its wall expression (2.3).

The angular rotation is divergence free. Writing rho=|f|^2, Re(fbar Rf)=Rrho/2 and integrating the derivative of rho yields

    Re K=(k^3/2) integral [m_e Rm_b-(Rm_e)m_b]rho,
    Im K=k^3 integral m_e m_b Im(fbar Rf).

Both formulas have the stated constants and signs. The imaginary term contains angular phase current; it is not in general an intensity moment.

For h=t d, exact translation preserves the coefficient-one plane and gives f_h=exp(ikt(1-theta dot d))f. Choose unit e perpendicular to d, a=d cross e and b=d. Then R_a(theta dot d)=-e dot theta and R_a phi=kt(e dot theta). Direct substitution yields

    K_h-K=-i k^4 t integral (e dot theta)^2(1-d dot theta)|f|^2.

For a nonempty original obstacle the integral is strictly positive, since f is nonzero on an open patch and the polynomial weight cannot vanish on that patch. The test therefore works on actual physical translated obstacles and detects every nonzero axial translation. It introduces no new measured incidence.

## 4. Polynomial moments and recovery of phase

Let P_j(zeta)=zeta_j-ikd_j. On the real sphere, sum_j |P_j(ik theta)|^2=k^2|theta-d|^2. Taking P=P_j and Q=P_j r in the constant-coefficient pairing, summing and dividing by the nonzero known k factors recovers all polynomial moments of |theta-d|^2 rho. Polynomial restrictions separate points and contain constants and conjugates, hence are dense in the continuous functions on the compact sphere. These moments determine the continuous rho; the vanishing weight at theta=d causes no invisible point mass in this function class.

In the postrotation hierarchy subtract the known term conjugate(P)(R Q)rho. The remaining moment is conjugate(P)Q fbar Rf. With the same P_j,Q_j choice and sum, it recovers all moments of k^2|theta-d|^2 fbar Rf. Thus all three rotation-current fields are recovered, again using continuity at d. This step correctly includes the derivative of the polynomial factor in Q; it is not silently discarded.

If f_1 and f_2 have the same recovered data, on an open patch where f_1 is nonzero put g=f_2/f_1. Equal intensity gives |g|=1, and current equality gives |f_1|^2 gbar R_a g=0. The three rotations span the tangent plane, so g is constant on a connected subpatch. Real-analytic continuation of f_2-c f_1 gives the same constant throughout the connected sphere. This avoids any division at a zero and any unsupported phase continuation through nodal sets. The complete hierarchy therefore determines a nonzero analytic far field up to one constant phase, as claimed.

## 5. Forward optical anchor and its limitation

The zero-extension representation gives f(theta)=-(1/(4 pi)) integral exp(-ik theta dot x)q. Using s=-p and partial_nu s=q-ik(d dot nu)p on the complete original wall,

    Im integral conjugate(s)partial_nu s
       =-Im integral conjugate(p)q+k integral d dot nu
       =4 pi Im f(d).

The normal integral is zero on every closed complete material boundary. The outgoing flux is k integral |f|^2, giving exactly Im f(d)=k integral|f|^2/(4 pi)>0. There is no free amplitude in this normalization.

For z=f(d)=A+iB, B>0, imposing only Im(cz)=B with |c|=1 leaves cz=z or cz=-conjugate(z). Hence c=1 or c=-conjugate(z)/z, and these coincide precisely when A=0. The packet correctly treats the second possibility as algebraic, not as an actual second obstacle. A measured full complex f(d), which is already original data, fixes c=1. Optical positivity alone is not being substituted for that measured linear datum.

## 6. Differentiated zero extension retains a layer

With U_tilde=1_G U and complete zero physical trace, grad(1_G)=nu delta_Gamma and T_b U_tilde=1_G T_bU. Applying R_a gives exactly

    R_a T_b U_tilde=1_G R_a T_b U+(X dot nu)(b dot nu)q delta_Gamma.

The displayed layer may vanish in special geometry/direction combinations, but its general formula cannot be omitted. Both operators commute with Helmholtz distributionally, so the transformed source is R_a T_b(q delta_Gamma), not zero. For a same-data physical pair the compact difference includes all hidden-fluid values, and applying the operators retains the difference of these full layers and wall sources. No zero-boundary cavity eigenfunction is obtained by dropping them.

## 7. Fixed-geometry matrix and complete-data uniqueness

Linearity gives q_lambda=sum lambda_j q^(j) and A_lambda=sum lambda_j a_j. Sesquilinearity of B yields the exact quadratic form lambda* M lambda, with the matrix entries and k^3 normalization shown in FIXED (2.2)–(2.4). Its Hermitian real/imaginary parts are ordinary Hermitian quadratic forms on C^m. The same-domain Cauchy residual is automatically zero for every lambda; this does not set the measured-data residual to zero.

Extend w_lambda into D_j as lambda_j p. It is continuous, its outward normal jump is q_lambda, and its distributional Helmholtz source is q_lambda delta_Gamma. The outgoing subtraction gives w_lambda=-S_k q_lambda in the exterior, proving the complete-wall linear forward row with sign -1/(4 pi). This is a declared mathematical extension, not a physical evaluation through a solid.

The map L_D:lambda to A_lambda is injective by outgoing uniqueness and nonvanishing p on every wall. The complete hierarchy implies A_lambda=c f; the nonzero measured forward value forces c=1. Comparing two candidate lambda then proves the stated at-most-one result. When f is the actual physical response on this same D, lambda=(-1,...,-1) exists and is the unique solution. No cross-geometry injectivity follows.

The unequal-level two-ball test correctly distinguishes automatic identities from measured full-hierarchy equality: projective equality and injectivity would otherwise require (-1,0)=c(-1,-1). The zero-forward test for m>=2 also checks out: the forward row is nonzero at the physical vector, hence has a nontrivial kernel, and nonzero lambda in that kernel retains a phase ambiguity under every homogeneous Gram entry plus the zero anchor.

## 8. Actual first-version finite-basis defect and hostile specialization

For a fixed candidate D the Hermitian forms span a real vector space of dimension at most m^2. A finite basis therefore determines all hierarchy values **between two candidate fields in the same response space**. In V1 the assertion that equality of the basis values implies equality of the entire hierarchy, in the surrounding comparison with an arbitrary analytic target f, omits a target-consistency condition. A relation between forms restricted to the candidate response space need not hold for an external target. The complete-hierarchy uniqueness claim above is unaffected, and even the finite-basis-plus-anchor map is injective among candidate lambda. What fails is certification of full target fit from those finite equalities alone.

Here is an exact physical countertest, requiring no genericity or numerical residual. Let the fixed candidate D be one ball, so m=1. Every restricted Hermitian form is a real multiple of |lambda|^2. Choose the positive intensity pairing B_Gamma(T_e w_lambda,T_e w_lambda), for e perpendicular to d, as a one-element basis of that real span. Take the target f_h from the actual translated ball D+t d with t nonzero. It has identical intensity and the identical measured forward value f_h(d)=f_D(d). The candidate lambda=-1 therefore matches the entire chosen finite basis and its forward anchor. Nevertheless section 3 above gives a nonzero difference in a nonaxial mixed hierarchy entry. The fixed-space linear relation expressing that entry using the chosen basis does not hold for this external physical target.

This is not a counterexample to the original full-data problem: the two full complex far fields differ. It is an exact counterexample to the overbroad finite-basis data-consistency implication in V1. The lead independently identified this same scope issue. The author adopted the supplied translated-ball specialization and repaired the finite-basis scope in V2. Because this specialization was supplied by me, its use in V2 needs a separate nonauthor check; the independently authored core operator and hierarchy arguments are reviewed above.

## 9. Pair factorization and terminal strength

Writing delta f=f_1-f_2, the lowest mixed difference is exactly

    k^3 integral m_e[conjugate(delta f)R_a(m_b f_1)
                    +conjugate(f_2)R_a(m_b delta f)].

One addition/subtraction verifies the factorization. With mu=q_1 delta_Gamma1-q_2 delta_Gamma2, delta f=-mu_hat(k theta)/(4 pi), so the entire expression is zero under the already supplied full-complex same-data hypothesis. There is no remaining coercive defect. Individual injectivity of L_D1 and L_D2 cannot be applied across their different domains or used to continue a physical field through an unavailable region.

First open physical arrow: injectivity of D to L_D(-1,...,-1), retaining the original complete walls and actual hidden-fluid continuations. This review neither proves nor refutes it.

## 10. Dependencies and reproduction scope

The primary local source inspected was SCWGS2011, DOI 10.1002/cpa.20378, exact text hash in B1_PHASE_INPUT_BINDING.json: section 1.1 normal/radiation conventions and representation, section 1.3 flux calculation, differentiated expansion (2.12), and full Lemma 2.4 proof. The source confirms these standard exterior facts. Its star-shaped coercivity theorem is not imported. The current surface, moment, phase and distribution calculations are reconstructed directly above; B2 V2 supplies only the already reviewed complete fixed-wall return.

The author native searches are bound as provenance, not premises; their off-target results are not used. An independent targeted native query was also executed for the phase/current reconstruction. No numerical experiment, finite harmonic truncation, author consensus or formal service pass is used as proof evidence.

Reproduce the audit by checking the exact formulas in sections 1–7 and 9 against the immutable inputs, then apply the translated-ball calculation in section 8. B1_PHASE_BIND_INPUTS.py uses the installed interpreter and standard library to reproduce author/frozen byte equality and dependency hashes. The complete V2 was then separately read and bound as detailed below; its author-announced SHA256 agrees with the locally computed hash. The initial report remains preserved as B1_PHASE_REVIEW_V1.md.

## 11. Complete V2 delta review, provenance and role boundary

The exact V2 bytes restrict the finite-basis implication to two responses already in the same V_D=L_D(C^m). For an arbitrary external target the text now states that finite equalities and a nonzero forward anchor give at most one candidate coefficient vector, not a complete fit. The entire target hierarchy remains required to certify the latter. This repairs the first-version unsupported implication while retaining the valid complete-hierarchy theorem. At-most-one with finite data follows by comparing two hypothetical candidate fits to each other; they do belong to V_D, so the finite basis gives their complete hierarchy equality and the common nonzero forward value removes phase.

V2's separately supplied analytic weighted-reflection test was independently checked here. With W=|theta-d|^2, I_n=integral W^n|a|^2, and c=2I_2/I_3, the target f=(1-cW)a has f(d)=a(d) and

    integral W|f|^2=I_1-2c I_2+c^2 I_3
                  =I_1-4 I_2^2/I_3+4 I_2^2/I_3=I_1.

Here I_3>0 since a is nonzero on an open patch; (1-cW) is not constant on such a patch. Thus f is not a constant phase multiple of a and the complete hierarchy differs. The example is correctly labeled analytic and auxiliary. It provides an independent check of the same false implication without treating the reviewer-supplied translated-ball specialization as independently audited by its supplier.

The new V2 section 9 also reconstructs the carrying standard steps: complete outgoing spherical coefficients give zero-far-field uniqueness, Green flux gives entire outgoing uniqueness, the compact-source integral gives far-field analyticity and all fixed-order differentiated expansions, and the exact H/J moment calculation recovers projective phase. These steps are valid on the stated connected actual exteriors. The harmonic lift u(x)exp(kt) is harmonic in four variables because Delta_x u=-k^2u; local harmonic analyticity therefore gives the required Helmholtz unique continuation. No continuation through an unknown second solid is deduced. The added section does not rely on the flawed finite reduction.

V2 now explicitly cites only B2 V2 and its corrected matching-dependent compactness. The original B2 V2 bindings and prior review remain unchanged. The pair factorization and complete differentiated layers remain intact.

The first V2-binding attempt detected that the unversioned author path FIXED_GEOMETRY_RETURN.md had changed. This was not silently accepted: the exact first-reviewed bytes were located unchanged at FIXED_GEOMETRY_RETURN_V1.md. The unversioned path is an intermediate version with SHA256 ec8884d58d8e78ab9bb92642e3e8ccad14dc4a24174e0fa664c27821dac5d12b, not the final selected object. The first failed check is preserved in B1_PHASE_BIND_V2_FIRST_ATTEMPT.log. The current source audit and final author manifest are separately frozen; the earlier source audit remains in the initial snapshot.

B1_PHASE_V2_BINDING.json, B1_PHASE_BINDING_CHECK.log and B1_PHASE_V2_DELTA.patch bind the selected final version and disclose the relocation. The final author-announced phase/proof/V2 hashes and author manifest hash were matched. Reproduce this current binding with the installed standard-library interpreter:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_081/reviews/PHYSICS/B1_PHASE_BIND_V2.py

The earlier B1_PHASE_BIND_INPUTS.py is the initial-snapshot utility; its original author-source-audit equality assumption is no longer a current-path claim. All initial frozen bytes remain hash-bound. No author artifact was edited by this reviewer.

This completes the assigned complementary analytical review. The verdict remains a research CHECKPOINT with one open original arrow: injectivity across geometries of D to L_D(-1,...,-1). Scoped correctness, phase recovery and fixed-geometry coefficient determination do not establish that arrow. No proof service or formal gate was called.
