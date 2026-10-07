# C083 independent PHYSICS first audit card

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Object: a **hypothetical distinct admissible same-data pair**, with its two actual physical branch fields. No current author proposal was read before this card. This is a diagnostic review framework, not an author proof or service acceptance. Original alternatives A/B remain UNRESOLVED.

## Exact hypotheses and dependencies

The original fixed k>0, d in S2 and coefficient-one p=exp(ik x dot d) remain fixed. Each Dj is bounded open with one-sided C-infinity boundary and connected exterior Gj. Its actual field Uj=p+sj is sound-soft; only sj is outgoing. Equal far fields imply U1=U2 on the unbounded connected common exterior E, not automatically on a bounded common component H.

Read in full: original input; current USER_ATTACHMENT; COMMON_INPUT; C082_SCOPE; A4_FOLLOWTHROUGH_REPAIRED_2; B4_CARRYING_FOUNDATIONS. The first A4_PROOF_REPAIRED read was output-truncated and is not claimed as a fully checked dependency. The present card uses the explicit Green calculations below and the exact old hidden-pocket identities. It does not rely on any old service verdict, affine theorem, component-contact classification or current author candidate.

## 1. Branch-domain and whole-boundary test

For every retained open fluid cell C_alpha, require an explicit index j(alpha), C_alpha subset Gj(alpha), and F=Uj(alpha) there. The union of these cells, their fluid interfaces, and any separately proved analytic continuation regions must cover the ENTIRE new exterior. A formula for Uj inside Dj is not an actual branch evaluation. Zero extension into Dj is material bookkeeping and has a wall source; it is not Helmholtz continuation.

Each codimension-one piece must be classified as (a) fluid-fluid interface, (b) material-fluid wall, or (c) no longer a boundary. Provide the complete compact boundary, the material side in every chart, and all joining neighborhoods. A vanishing value on a chosen face does not provide the remaining faces needed to close a positive-volume separator. A zero-thickness cut is not an admissible obstacle.

**Failure trigger:** a region, old wall patch, cap, edge collar, or new smoothing face has no actual field and boundary condition assigned to it.

## 2. Exact wall-source ledger

Let A be a proposed admissible obstacle, G its connected exterior, F its proposed total field, and n_A the normal from A into G. Assume the regularity and homogeneous PDE that a physical candidate must have, and F=0 on its WHOLE wall. Write W=F on G and W=0 on closure(A). For every compactly supported smooth test phi, Green's identity gives

    <(Delta+k^2)W,phi>
       = integral_boundary(A) (partial_n_A F) phi.

Indeed the outward normal of G on its inner wall is -n_A; the boundary term F partial_n_G phi - phi partial_n_G F reduces to +phi partial_n_A F. Thus every genuine material face retains q=partial_n_A F. No zero normal condition is required. Conversely, with an internal fluid interface S and a single chosen normal from minus to plus, the distribution is

    integral_S [partial_n F] phi - [F] partial_n phi.

Both jumps must vanish on a fluid seam. These are old tests, explicitly reused rather than counted as a new result.

An additional global consistency test fixes the sign and all walls at once. With Phi_k(z)=exp(ik|z|)/(4pi|z|), so (Delta+k^2)Phi_k=-delta, the outgoing representation is

    W-p = - integral_boundary(A) Phi_k(x-y) q(y) dS_y.

To verify it, the difference between the two sides solves homogeneous Helmholtz distributionally on all R3 and is outgoing outside a ball; the entire outgoing uniqueness argument in B4 foundations F3 makes it zero. In particular the potential equals p inside A, and in the standard far-field normalization

    s_A^infinity(theta)
       = -(1/(4pi)) integral_boundary(A) exp(-ik theta dot y) q(y) dS_y.

This is a necessary consistency identity, not a new realization theorem. A proposed source density must equal the actual exterior normal response of the displayed F on every face. On a new face carrying Uj, use its derivative in the NEW material normal, not an old normal by name. On a removed original wall now inside fluid, retain a distributional source unless an actual continuation/matching proof removes it. Sources buried entirely inside material are excluded from the new boundary only after the field/material bookkeeping proves that they are buried.

**Failure triggers:** forgetting an original buried-to-exposed face; reversing only one normal; deleting the new separator's q; imposing q=0 as a material law; or showing only that a signed source has zero far field and then declaring it a realizable new obstacle. Nonradiating source cancellation is not physical normal-response compatibility.

## 3. Hidden-pocket complete-data test

For a bounded connected H subset G1 intersect G2, delta=U1-U2 is the actual analytic difference on H. On P1 subset boundary(D1) intersect G2 incident to H, using n1 from D1 into G1,

    delta=-U2,
    partial_n1 delta=partial_n1 U1-partial_n1 U2.

On P2 subset boundary(D2) intersect G1,

    delta=U1,
    partial_n2 delta=partial_n2 U1-partial_n2 U2.

If the author uses the outward normal of H on those patches, both normal formulas change sign. Neither displayed value is automatically zero. Each mouth between retained fluid regions requires its actual value and normal trace, not only a zero value, an integrated flux, or equality inherited from E. If a separator disconnects H locally, each resulting retained component still requires a global path to the new exterior; local disconnection of H is not itself inadmissibility. Nor does local connectedness of one retained piece prove global exterior connectedness.

**Failure triggers:** delta in H_0^1(H) without proof; delta assumed outgoing in bounded H; both mouths silently assigned one common branch; a proportional-field exception with factor unequal to one treated as equality; or component-wise zero total flux substituted for trace matching.

## 4. Exact resonant compatibility hostile test

This is an AUXILIARY Helmholtz model for checking a claimed single-valued interior DtN step, not an obstacle pair and not a new carrying theorem. Let B_R be the ball with R=pi/k and

    e(x)=sin(k|x|)/(k|x|),   e(0)=1.

Direct radial differentiation gives (Delta+k^2)e=0, e=0 on the sphere, and partial_n e=-1/R there. If a C2 Helmholtz function v on the closed ball had boundary value v=1, the second Green identity with e would give

    0=integral_boundary(B_R) (v partial_n e-e partial_n v)
     =-4pi R,

which is impossible. Meanwhile v=0 and v=e have the same zero Dirichlet trace and different normal traces. Thus Dirichlet data at resonance can be incompatible, and when compatible the normal response can be nonunique. Full actual Cauchy data avoid both false inferences.

For a general smooth bounded test cell and any Dirichlet eigenfunction e at k^2, the same explicit Green calculation demands integral f partial_n e=0 for the chosen value trace f. If such a relation is claimed as a new physical obstruction, the author must derive its f from the actual original fields and explain what it adds beyond their already satisfied PDE. A freely chosen f is only an auxiliary failure test.

## 5. Global incident and radiation test

Verify F=p+outgoing outside a common enclosing ball with the SAME p and coefficient one. Equality to either actual branch on the whole exterior of that ball suffices. Radiation of F itself is wrong. A mixture aU1+bU2 requires a+b=1 near infinity; any spatial coefficients require the exact remaining volume source to vanish. Uniqueness may then identify a fully legal candidate field, but it cannot supply a missing legal boundary.

## 6. Endpoint and implication test

First classify the proposal as a hypothetical-pair recombination, an independently specified actual obstacle, or an auxiliary model. If it assumes the original pair, recovering D1 or D2 is a control case and cannot be a new counterexample. State how any proposed A differs from BOTH endpoints as a set. Failure of one static selection is not a contradiction of the original pair unless a separate necessary reduction puts every pair into that selection class.

## First open arrow and disposition

Exactly one first open arrow for the proposed separator route remains:

    selected actual branch regions and zero faces
      -> a complete smooth one-sided positive-volume material separator
         whose entire connected exterior carries the prescribed actual field.

The card supplies independent failure tests for that arrow. No complete author candidate has yet been assigned, so none has been accepted or rejected. Every new carrying statement first derived by this reviewer must receive a different reviewer before promotion. No verifier called.

## Reproducibility

Recompute the Green signs with n_A outward from material; evaluate the radial derivatives of e above; compare each future candidate face against the ledger; and bind the exact candidate statement/proof bytes before full review. Search artifacts and input hashes are preserved alongside this card. No computational or numerical claim is made.

Terminal verdict: CHECKPOINT.
