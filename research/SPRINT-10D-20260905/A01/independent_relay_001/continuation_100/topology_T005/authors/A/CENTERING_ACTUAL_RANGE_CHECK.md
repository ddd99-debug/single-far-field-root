# Actual range under centering and finite incident augmentation

AUTHOR A independent applicability check requested by lead. AUTHOR_RESEARCH; not a new terminal theorem. Source provenance: complete results/c018_topology/T004/authors/B/PROOF.md and SOURCE_ANNIHILATOR_AND_OUTER_ESCAPE.md read. The former's §§2–4 already give the full real adjoint, nonradiating classification, exact Hilbert-range criterion and original-plane translation kernel. C099 FINAL_CLARIFICATIONS and FINAL_SCOPE_AND_PROVENANCE_NOTE govern its unrelated preserved patch/provenance wording. No historical verdict is used.

## 1. Actual full operators

At an exact nested p pair write a=∂ν_AU, b=∂ν_BU, E=Tr_B P_A and

    L(h,t)=−E(a h)+b t,
    M f=f|B−E(f|A), h,t REAL.

Let H be a real Hilbert completion of the two controls for which these maps and the stated centering are bounded. The L² adjoint formulas from T004 B use actual surface measures. If analytic spaces are used instead, their dual operators must be transported honestly; their duals are not automatically the same L² functions. No division by a or b is used below.

## 2. Endpoint centering leaves exact range unchanged

Let a_tr=(ν_A·e3,ν_B·e3) be the actual joint translation kernel, L a_tr=0, and let ℓ on H be a bounded real centering functional with ℓ(a_tr)=1, depending on the inner control if desired. Put

    P0 x=x−a_tr ℓ(x), H0=kerℓ.

Then P0 maps H onto H0, L P0=L, and

    ran(L|H0)=ran L, closure ran(L|H0)=closure ran L. (2.1)

This is exact: for any Lu=e, P0u is a centered solution of the SAME equation and ||P0u||≤(1+||a_tr||||ℓ||)||u||. The converse inclusion is immediate. Thus centering removes a redundant solution direction; it cannot create attainability of a source forcing or remove an existing annihilator. This is not a dimension count.

In Hilbert adjoints, writing L0=L|H0 gives L=L0P0 and L0=L inclusion. Consequently

    ker L0*=ker L*,
    ||L0*ψ||≤||L*ψ||≤||P0|| ||L0*ψ||.              (2.2)

These identities follow from the two factorizations. The exact range criterion from T004 B is therefore equivalent up to ||P0|| for the centered and uncentered operators. It requires a FINITE constant C_e such that

    |Re〈ψ,e〉|≤C_e||L*ψ|| for all ψ,                (2.3)

not only vanishing on ker L*. The Riesz extension proof of that criterion is retained; it gives an H solution, not automatically smooth/analytic physical velocities or nonlinear control.

## 3. Why nonradiating compatibility is automatic for actual source forcing

Let φ be ANY member of the COMPLETE shell Dirichlet eigenspace, with no simplicity assumption, and put b_φ=∂ν_Bφ. For any entire incident variation f, the actual field V=f+P_A[−f|A] has zero inner value and outer trace M f. Second Green identity with conjugate φ over the actual shell gives

    ∫_B conj(b_φ) M f dS=0.                         (3.1)

Both fields solve the same Helmholtz equation. The inner term is zero because BOTH value traces there are zero; on the outer wall φ=0. Shell orientation therefore does not change the zero identity. There is no outgoing assumption on V itself and no extension through solid. The complete boundary and all modes are present.

T004 B identifies the nonradiating adjoint elements as ψ=b_φ subject to the two real normal-phase conditions. For each such ψ, (3.1) makes the real pairing with EVERY source forcing M f vanish automatically. In particular it holds for f=q0, p−q0, Q1,Q2 and R=(∂3−i)q0, whenever these are entire legitimate inputs. Thus adding incident controls cannot hit those nonradiating annihilators. No cokernel dimension follows from the shell eigenspace alone, because radiating adjoints were not excluded in T004 B.

The full complex identities (3.1) for all φ are stronger than the selected real annihilator tests, but they constrain the source-response subspace; they do not assert that arbitrary target functions satisfy them. The old reduced real inverse cannot be declared contradictory just by counting these shell constraints. Its target projection, outer real elimination and flux equation must be compared as operators.

## 4. Third incident control and endpoint slope

At an exact p pair, M p=0, so the affine slope has forcing M(p−q0)=−M q0. Its attainability is unchanged by centering, by (2.1). Augmenting with a third source response G_R=M R, or its correctly transported scalar projection, changes the equation by a real finite-rank column. Any ψ annihilating the augmented full range must obey

    L*ψ=0, Re〈ψ,G_R〉=0,

and likewise the Q_j conditions if these are retained. All nonradiating ψ already satisfy the added conditions by (3.1). A radiating ψ could pair nontrivially with G_R or could annihilate it; neither alternative has been proved for the actual endpoint. Therefore a third source cannot simply be labeled a missing-cokernel control.

For t<1, if the lead's exact translation identity is L a_tr=−εG_R with ε=1−t≠0, then G_R already belongs to ran L and adding this column does NOT enlarge its exact range. The augmented null vector (a_tr,−ε) allows centering as above. At ε=0 that source-range conclusion no longer follows by division. This is an applicability observation under the lead's identity, not an independent derivation of its (1−t) bound.

The remaining actual endpoint test is the dual bound (2.3) for e=−M q0 using the appropriate augmented centered adjoint, including radiating and near-annihilating dual states. Proving only that every exact annihilator is nonradiating would establish a closure-of-range compatibility, not the required uniform or even finite control cost. No upper bound of this kind has been obtained by AUTHOR A.

## 5. Relation to the independent phase countertest

The common-phase round family in GLOBAL_RETURN_OR_OBSTRUCTION.md supplies an independent compact all-mode failure which survives ANY finite centering and finite incident augmentation. It is not evidence that an exact p endpoint has common phase. It demonstrates why finite-dimensional counting and subtraction of a translation pole alone cannot establish a global inverse. EARLY_PLANE_ACTIVATION_AND_ENDPOINT_RANGE.md gives actual forward perturbation estimates and a necessary lower cost near that family, but no upper control estimate on a bypass branch.

First open arrow: a quantitative exact-range bound for the actual centered affine source forcing on the actual deformed solution set, sufficient for a complete continuation with vanishing endpoint controls and legal geometry.
