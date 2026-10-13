# B1.004 — exact nearest-prior comparison after root convergence steer

## Read scope and authority

Read the FULL local B29 CANDIDATE_STATEMENT.md, and FULL proof §§0–6 (lines 1–978) plus §9 (lines 1249–1407), at:

    data/c018_topology/RH_CB_UNIQUENESS_MAX_TO_1PCT/20261013T041641Z/input/foreign_full/results/max/round29/

The remaining proof §§7,8,10 were not read or imported. The exact cosine-collar statements were seen in the complete statement and in the tail of §6/§9, but none of their conclusions is used. Their predecessor 8648267cb5989c98 is NOT treated as established for J-U001. The later four Stage07 fact scopes are not needed for the present no-collar calculation. No favorable verdict, filename, or acceptance count is used as a mathematical premise. SHA-256 bindings are recorded in READ_BINDINGS_007.json.

## Comparison

| B1 item | Exact nearest B29 passage | Actual delta |
|---|---|---|
| V=zeroext(U1)-zeroext(U2), whole-wall relative source and hidden values | Proof §2, (2.3)–(2.4) and final relative-field paragraphs | Reused exact starting interface; no novelty claim. |
| T_d U=(d·∇-ik)U outgoing | Statement parts 1–2; proof §1 (1.1)–(1.2) | Minus B29's v_D. Reused. |
| f=(a·ν)q and g=a_T·∇Γq-[H(a·ν)+ik(a·d)]q | Proof §4 (4.2)–(4.5), and §3 general constant-e force derivation | Constant-translation specialization/polarization. Not a new physical restriction. |
| Complete 3×3 translation radiation matrix | Proof §4 full mixed Green form (4.4); actual source equation §2 | Three translations in the same established Green mechanism. Its size and strict positivity are not a new inverse theorem. |
| Trace force sign | Proof §3 (3.7), §5 (5.1)–(5.2) | Exactly Q_d=-Fwd, constants agree: beta*k=k²/(8π²). Reused. |
| Actual tangential phase transport retained | Proof §4 (4.12), §5 (5.5)–(5.6) | Already present. Cannot be relabeled a new source correlation. |
| Affine first-order rigidity | FULL proof §6 (6.1)–(6.7) | Already a stronger single-object rigidity mechanism than abstract Gram positivity. No affine relation has been deduced for J-U001 from its two zero walls. |
| Failure of joint injectivity from individual positive definiteness | FULL proof §9, especially (9.7) | Already explicitly established. The 3×3 variant below has the same diagonal kernel. |
| Actual Ωj cut fields and their finite component bound | B1.003 §§1–3, using only B29 §0 regularity/continuation | Additional explicit pair-specific bookkeeping and exact spectral consequence in this role. Not claimed literature-first or sufficient for X uniqueness. |
| Hidden cross-energy defect | B1.003 §6, from the SAME cut fields | Explicit correction term identifying why hidden equality and a homogeneous V equation cannot be inserted. No asserted sign. |

## Exact joint-kernel check for the 3×3 variant

With R=R(F)>0 from record 002, the derivative combinations of the two actual fields have radiation norm

    (a1-a2)* R (a1-a2)
      = (a1,a2)* [[R,-R],[-R,R]] (a1,a2).

Its kernel is exactly a1=a2, of complex dimension three. Actual matched derivatives use a1=a2 and belong to this kernel. Consequently replacing B29's two derivative fields by three translation fields does not repair the already identified joint-injectivity gap.

## Source-rigidity attempted implication and first gap

B29 §6 starts from an actual CONSTANT-coefficient relation between outgoing derivative fields, derives a real affine Killing relation, uses the own-wall value s=-p, and proves the physical symmetry restriction. Two distinct zero walls do NOT supply that starting constant-coefficient relation. Cauchy equality on E instead says that the same operator applied to U1 and U2 agrees there; it lies on the joint diagonal and does not compare two different derivatives of a single field.

Therefore the first missing implication would be:

    actual two-wall/hidden correlation
      -> nontrivial affine derivative relation on a connected OWN exterior.

No argument here establishes that implication. Importing the conclusion of §6 without its derivative-relation hypothesis would be a false application. We do not attempt it.

## Current outcome

The new work is limited to the exact cut-domain/cross-energy reconstruction and the tested exposed-wall localization. All reused source/radiation identities remain useful dependencies but contribute zero new uniqueness coverage. N/X/CB/SC OPEN; FRESH_NOT_SUBMITTED; NOT_FORMALIZED. This correction is append-only and does not alter records 001–003 or inherit any prior acceptance.
