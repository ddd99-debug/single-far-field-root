# Independent nonauthor pre-audit: complete selected C082 theorem

Terminal verdict: CHECKPOINT.

## Exact review binding

The carrying statement is phase_076/S_DRAFT2.md, 3387 bytes, SHA256 987eb8827b91ee6d7f971a42b6f26b69e23ecd2fca7c861c0aa7a54f424145bd. The carrying complete proof is phase_076/P_DRAFT1.md, 43359 bytes, SHA256 7b31816287f930aca1b9d201b8df7e8fae9f2c8d2002694425a9fd7afd419c15.

Exact local snapshots are LEAD_S_DRAFT2_REVIEWED.md and LEAD_P_DRAFT1_REVIEWED.md. The earlier S_DRAFT1 snapshot is preserved and is not the carrying statement. DRAFT2 removes the ambiguity in part(B) by explicitly requiring D=D2, U_D=U2, w_D=w2 when V=Omega. The proof already uses that intended binding.

This is an independent nonauthor **pre-audit** of these exact documents, not the independent verifier service, a final post-verifier audit, or an original-goal verdict. The affine commutator/rough-domain argument was reconstructed before reading the lead's complete draft. The reviewer contributed no edits to either author file. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; configured gpt-6-astra/ultra; effective backend unverified.

## Assessment

No critical mathematical error or missing implication was found in selected parts (A), (B), or (C) at the stated scope. The actual affine shape differentiability, the two-real-phase Gram identity, the semidefinite obstruction, both rough quotient bounds, the slab constant, and the appended frequency proof form a complete conventional PDE argument under the explicitly stated smooth physical-wall layer calculus.

The smooth-boundary operator and trace mapping facts are justified at the standard theorem/proof-outline level in the text; this is not a formal construction of potential theory from first principles. Their use is appropriate for the stated compact C-infinity physical boundaries, and no such mapping theorem is applied to the rough derived boundary.

## 1. Shape analyticity and the actual physical response

The actual path Phi_t(x)=(I+tM)x+t b is locally an orientation-preserving affine diffeomorphism. It preserves the entire admissible class and pairwise distinctness. The fixed plane is not pulled back and substituted for a different incidence; its trace on the actual moving wall is exactly exp(ik Phi_t(y).d), with coefficient one.

The normal and area formulas are correct:

    nu_t(Phi_t y)=A_t^{-T}nu/|A_t^{-T}nu|,
    J_t=det(A_t)|A_t^{-T}nu|.

The delicate double-layer singularity retains its second-order cancellation. More explicitly,

    nu_t(Phi_t y).(Phi_t x-Phi_t y) J_t(y)
       =det(A_t) nu(y).(x-y).

The right side is O(|x-y|²) on the original smooth wall and has analytic t dependence. Also |A_t(x-y)|/|x-y| stays bounded above and away from zero uniformly in the unit difference direction for small t. These facts justify the stated uniform weak-singular analytic kernel estimates. All components are retained in the fixed integration surface.

Combined-field invertibility at t=0 follows from the appended impedance energy argument without an interior Dirichlet nonresonance assumption. Local analytic inversion gives transported density dependence. Standard up-to-wall layer mapping in higher smooth norms supplies the material derivative; differentiating the moving zero trace yields w+X.grad U=0 on the whole wall. At fixed k, the differentiated enclosing-sphere representation proves that the Eulerian w is homogeneous and outgoing and has exactly the actual far-field derivative. The proof never assumes that affine pullback preserves the Laplacian.

## 2. Rough comparison and every Gram entry

Rellich comparison is used only on the unbounded common component E. Equal shape derivatives give w1=w2 there, and base equality also gives equality of the gradients. Hence z1=z2 on E for z_j=w_j+X.grad U_j. The fixed geometry Omega includes hidden fluid pockets; there is no across-solid evaluation.

The whole own-wall zero traces of z_j give z2=0 on every boundary piece of Omega. The Lipschitz zero extension is a first-order statement only. The same distance-cutoff estimate supplies H01(Omega); no collar rate, finite perimeter, normal trace theorem or artificial smoothness is needed.

The commutator sign and index contraction are correct:

    (Delta+k²)z_b=2 S:Hess u_b.

The weak equation tested with u_a gives

    B(z_b,u_a)=-2 integral u_a S:Hess u_b
              =2 integral grad u_a.S grad u_b.

The first equality holds distributionally and the integration by parts uses the H01 test. The left side is zero since z_b is H01 and u_a is a homogeneous eigenfield. This proves all four real Gram entries; symmetry gives three distinct conditions. Testing only the complex field against its conjugate would be weaker, but the proof performs the separate real tests.

## 3. Semidefinite strain and the far-field lower bound

For S positive semidefinite with a positive eigenvalue, the vanishing summed energy forces a nonzero directional derivative of the compact H1 zero extension to vanish. H1 slicing on complete lines and compact support imply that extension is zero. This works for rank-one S and disconnected or irregular Omega, so no positive-definite assumption has been silently inserted. Negative semidefinite S reduces to -S.

Translation and skew parts do not affect this argument. They do not falsely become excluded on their own: if S=0 the stated conclusion does not apply. Simultaneous translations indeed preserve a base equality through their common phase factor. The resulting nonzero far-field derivative produces the stated pair-dependent linear opening by the L2 Taylor expansion; it does not exclude the equality at the base point.

## 4. Exact quotient constants and slab argument

For an actual bounded global nonzero component, U vanishes on its full boundary after the own-wall extension and belongs to H01 by the same cutoff; for V=Omega, DRAFT2 now supplies the correct U2/w2 binding. The material derivative z need only belong to H1. With m=||U||_2,

    B(z,U)=2E_S, E_S=integral grad U.S grad conjugate(U),
    ||U||_k=sqrt(2) k m.

Subtracting an arbitrary H01 function and applying the product-space Cauchy-Schwarz inequality yields exactly sqrt(2)|E_S|/(k m). For S>=sI this becomes sqrt(2)s k m.

For the slab bound, the compact H1 zero extension is zero outside the closed slab. Almost every line slice is H1 on the real line and zero off (a,a+L), so its endpoint traces vanish and the slice belongs to H01(a,a+L). The sharp one-dimensional bound is pi²/L². Thus E_S>=lambda pi² m²/L², giving precisely sqrt(2)lambda pi²m/(kL²). The occasional phrase 'supported in the open slab' should be read as zero outside its closure; no positive distance from its end planes is needed for the argument.

These are quotient-space distance estimates. The proof does not identify arbitrary quotient traces with ambient single-valued surface traces, and does not derive a uniform far-field inverse estimate from them. Therefore the reviewer's half-slit diagnostic does not invalidate this use.

## 5. Complete appendices

An executed standard-library comparison confirms that the complete appended A3 proof matches the previously fully reviewed 08d31fba snapshot after surrounding whitespace trimming; the B4 foundations match the assigned carrying file. The output is check_appendix_bindings_output.txt. This byte/content comparison is only a dependency binding; the earlier independent mathematical review supplies the A3 assessment.

The outgoing derivative cancellation, complex selfadjoint pairing, fixed rough defect, exact coefficient-one scaling, and frequency quotient constant remain valid. All smooth-wall/Rellich/analytic-continuation facts needed by the lead core occur in the complete appended foundations. Historical phase030 and literature references serve as provenance, not missing black-box assumptions. No historical verifier verdict is used as a proof premise.

## First unsupported implication and terminal scope

The first original open arrow remains: exclude or construct an isolated exact same-data pair at the prescribed fixed k,d. Neither the Gram condition nor semidefinite/frequency transversality makes the base coincidence impossible. The selected theorem explicitly preserves that limitation, and this pre-audit does not promote it to original uniqueness.

No unresolved critical gap is identified **within the selected scoped statement**. A final acceptance gate must use the exact service-submitted statement/proof and actual response, followed by the requested final audit; this pre-audit is not that gate.

## Reproduction

Read the two locally snapshotted carrying documents, verify their hashes, replay check_appendix_bindings.py using the authorized installed interpreter, and reconstruct the four analytical steps above. No numerical physical certificate, new package, nested agent, verifier call, Git action or canonical-state edit occurred in this review.
