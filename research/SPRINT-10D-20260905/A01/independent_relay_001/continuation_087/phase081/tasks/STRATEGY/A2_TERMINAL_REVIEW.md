# Strategy return on released A2 proof

Verdict: CHECKPOINT

Review level: non-author mathematical strategy review, not the independent verification service and not a root claim promotion. Original problem remains UNRESOLVED. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT; configured gpt-6-astra/ultra, hidden backend UNVERIFIED.

## Material actually inspected

Read A2/RESULT.md and the complete A2/PROOF.md, all sections 0–7; read exact_checks.py, EXACT_CHECKS_OUTPUT.json and REPRO.md. Independently reran the source with the authorized installed Python; output A2_EXACT_CHECKS_RERUN.json matches the displayed exact residual and 49 rational check results. Read the complete carrying F1–F4 module at phase_080/SUBMITTED_PROOF_REQ1.md, lines 719–778. No phase051 assertion is needed as a premise: A2 gives a complete direct stress proof, and the review below reconstructs the tested covariance from the original PDE. No unfinished B2, A1, D2 or D1 proof has been inspected or deemed correct.

## What A2 has established at author-proof level

The local wall calculation for shifted derivatives is consistent: on Gamma, v_a=(a dot n)q and partial_n v_a=a_T dot grad_Gamma q-H(a dot n)q-ik(a dot d)q. The imaginary Green flux gives precisely the matrix displayed in A2. Its right side depends only on |f|^2, and nonzero f on an open patch gives strict definiteness. The local density has mixed trace sign exactly as A2 states. The source sign and compact-support subtraction in its stress identity retain the original walls and both fields in every hidden overlap pocket. The dilation term and universal first-order classification are not removed by the proof.

I found no critical algebraic or domain error in those displayed arguments. That is a limited review finding; it is not a fresh-service acceptance. The exact test below attacks only a proposed terminal promotion of the tensor, not its validity.

## Exact physical countertest: translated actual balls

### Statement

At every original k>0 and d in S2, there are distinct admissible actual obstacles for the exact coefficient-one plane wave with identical A2 positive tensors, identical complete polarized forces and torques, but different complete complex far fields.

These are ACTUAL UNMATCHED PHYSICAL GEOMETRIES, not a hypothetical same-data pair and not an original counterexample.

### Complete proof

For any actual obstacle D and h in R3 define D_h=D+h and

    U_h(x)=exp(ik d dot h) U_D(x-h).

It solves Helmholtz on the entire true exterior G_D+h, has zero whole wall trace, and its incident part is exactly exp(ik d dot x), with coefficient one. Its scattered part is exp(ik d dot h)s_D(x-h), which is outgoing. Direct uniqueness identifies it as the actual U_Dh. The uniform expansion |r theta-h|=r-theta dot h+O(r^-1) gives

    f_h(theta)=exp(ik(d-theta) dot h) f(theta).               (T1)

Normals and area elements translate, and

    q_h(x+h)=exp(ik d dot h)q(x),
    j_h(x+h)=j(x).

Therefore the complete A2 matrix and ordinary force are translation invariant, directly on the physical wall as well as from (T1).

Now take D=B_R(0), with any R>0. Rotational covariance and direct uniqueness make U, q and each real phase q^alpha axisymmetric around d. Thus, for alpha,beta in {1,2},

    F^{alpha beta}=integral q^alpha q^beta n

is parallel to d. The polarized torque about the origin vanishes pointwise before integration, since x=Rn on the sphere. Choose h=(2pi m/k)d with any nonzero integer m. The boundary phase factor is one, so all polarized force vectors are unchanged. The translated polarized torque is

    torque_h^{alpha beta}=torque^{alpha beta}+h cross F^{alpha beta}=0.

The two complete positive tensors are equal. Nevertheless (T1) becomes

    f_h(theta)=exp(-i2pi m theta dot d)f(theta),              (T2)

which is not identically f. Indeed f is nonzero on an open spherical patch by the direct nonzero-scattering argument in A2. The phase factor in (T2) equals one only on finitely many latitude circles/points, a set with empty interior. Thus equality cannot hold on that patch. The obstacles are different smooth balls with connected exterior. Taking |m| large makes them disjoint if desired; no limiting or approximate argument is used. QED.

### Exact implication tested

This refutes injectivity of the tensor/force/torque data on actual original-wave obstacles. It does NOT refute an implication that also retains the entire complex far-field equality or compact signed-stress structure: these balls do not have that equality, so they are not a counterexample to such a stronger claim. A2's own first unsupported implication is accurately scoped.

## Stronger return: an entire symmetry-flux hierarchy retains axial translation ambiguity

Let T_a=a dot grad-ik a dot d and L_d=(d cross x) dot grad. Let A be any finite linear combination of positive-length words in these operators. Each generator commutes with Delta+k^2 and annihilates p; hence AU_D is homogeneous and outgoing on G_D. Constant derivatives preserve the outgoing expansion, and L_d is angular differentiation, so finite words preserve it as well. Denote the corresponding far field by g_A.

For h=t d, both generators commute with translation x->x-h: this is immediate for T_a, while d cross (x-h)=d cross x for L_d. Consequently

    A U_Dh(x)=exp(ikt)(A U_D)(x-t d),
    g_A,h(theta)=exp(ikt(1-theta dot d))g_A(theta).           (T3)

Every polarized outgoing-flux Gram entry

    K(A,B)=k integral_S2 conjugate(g_A)g_B

is therefore invariant under arbitrary axial translations. This holds for the full finite-word hierarchy, not merely the 3 by 3 matrix. For constant-coefficient words it is simply the cancellation of the common far-field phase in weighted |f|^2 moments; axial rotation does not differentiate that phase either.

Scope: this is an obstruction to a strategy using only those flux Gram data. It is not a classification of every possible higher-order/nonlocal method, and it does not prevent pair-specific phase-sensitive wall coupling. No differential operator is asserted to preserve a defect's zero boundary condition or eigenspace.

## Terminal interpretation and ranking evidence

A2 gives a genuine exact representation of known angular intensity moments in physical Neumann phase-current variables. That representation can be useful. Its positivity, however, is neither new measured information nor a sign on changing pieces of wall; the exact actual-geometry test above shows that all of its tested complete flux data fail to separate a large family of admissible translates. Expanding the same shifted-translation/axial-rotation flux hierarchy does not remove this failure.

Accordingly A2 should remain a supporting identity/source-discipline module. It should not consume one of the at-most-two principal terminal mechanism slots without a NEW proved coupling of the two actual wall currents or full complex phases that destroys the signed hidden-source cancellation. Merely increasing the number or degree of these flux moments is not the next useful task.

The four other reported avenues remain unranked because only their unfinished status, not complete proof evidence, has been released. No mechanism is selected in this return.

## Exactly one first open mathematical arrow

Full complex same-data equality plus the complete original pair's phase-sensitive Cauchy/source structure -> a prohibition of the hidden stress/Gram cancellation for every nonidentical admissible pair.

The tensor equalities do not supply this arrow; the translated-ball countertest shows why their standalone positivity cannot substitute for it.

## Search, source and reproducibility scope

Native theorem search for the translation law was actually called; raw response is SEARCH_TRANSLATION_RAW.json. It returned related two-dimensional and different-PDE statements. The useful acoustic paper was downloaded and its local definitions, Theorem 2.1 and associated proof paragraph read: Bo Zhang and Haiwen Zhang, paper_id=ZhangZhang-2017, arXiv=1610.05879v2, Theorem 2.1, considers bounded C2 planar obstacles with connected boundary and the same acoustic boundary type; translation by h multiplies its plane-wave far field by exp(ik(d-theta) dot h). That paper's proof points to earlier references. Its dimensional/topological setting is not imported here; (T1) is derived above directly in the original three-dimensional class. Its multiple-incidence/frequency repairs are outside the original target.

Reproduce the exact test by checking U_h in the original PDE, using its outgoing expansion, and the axial rotational symmetry of the actual ball. No Mie truncation, numerical residual, root location, or unknown original pair is used. The algebra-check rerun is supplemental to A2's written identities and does not numerically certify scattering.
