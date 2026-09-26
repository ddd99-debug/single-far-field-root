# Independent follow-through audit: B3 signed comparison and C1 response range

Terminal verdict: CHECKPOINT.

## Exact objects and acceptance boundary

Reviewer: C082 R_PHYSICS. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra/ultra; effective backend identity UNVERIFIED. No verifier, descendant, model launch, or author-file mutation occurred.

Reviewed objects:

1. phase_076/tasks/B3/NONNESTED_FREQUENCY_IDENTITY.md, SHA256 5ceb8a95ab2ad8e6f7c50ac5dbcc97577cee157023198337ea695b9894c0d522, 10,917 bytes: the complete file.
2. phase_076/tasks/C1/PROOF.md, SHA256 4a1d1671b45e04f758e3a3cd9f52d317a40a7be7fad6fb0dbb2a3e31560f01fc, 12,526 bytes: Sections 2–5 are the requested carrying claims; Section 1 was read for hypotheses and Sections 6–7 for scope context. This report does not audit the separate HOSTILE_TESTS file or its computational certificate.

No mathematical gap was identified in those requested claims under their explicit physical regularity premises. This is a separate informal nonauthor audit. These objects are OUTSIDE the pending selected A–C request and do not inherit any service result.

The complete A3 proof supplies fixed-obstacle frequency regularity if B3 or C1 is later assembled as a standalone submission. Its already inspected binding is 08d31fba1a55f319bfddd132ae096a030e22c812419aede0b41bc01b712a402a. The carrying smooth-wall/outgoing foundations were independently read. Their historical verdicts are not premises.

## 1. B3: sign and complete domain bookkeeping

Write A=partial_k(F1-F2), F=F1=F2 at the matched k, and V_j=partial_k U_j. The physical parameter family keeps both obstacles fixed, direction fixed, and coefficient one. Thus

    L V_j=-2k U_j,       V_j=0 on every old wall.

On each ORIGINAL smooth truncated exterior, Green's identity with conjugate(U_j) yields

    integral_S_R [conjugate(U_j) partial_r V_j
                   -V_j partial_r conjugate(U_j)]
       =-2k integral_(G_j intersect B_R) |U_j|^2.

Both inner-wall factors vanish by their proved own-wall traces. This is legitimate cancellation of Green terms, not an assertion that a restricted compact field is source-free.

Subtract the two identities before taking any limit. Equality U1=U2 holds on E only. The complete remaining volumes are exactly Omega1 and Omega2, so the right side is -2k(M1-M2). There is no subtraction of separately divergent infinite-volume quantities.

On the enclosing sphere W=V1-V2 is homogeneous outgoing. This follows by differentiating the exact outgoing representation of the base scattered difference: both zeroth-order Cauchy traces vanish there, eliminating the differentiated-kernel terms. Its ordinary far field is A.

For the plane part, with conjugate(p)=exp(-ik d.x), the exact sphere far-field formula gives

    integral_S_R [conjugate(p) partial_r W
                   -W partial_r conjugate(p)]=-4 pi A(d).

The sign agrees with the source test W=exp(ikr)/(4 pi r), whose L-source is -delta_0: the flux is -1. There is no uncertain oscillatory asymptotic interchange.

The conjugate-scattered term tends to 2ik integral A conjugate(F). Combining signs gives exactly

    4 pi A(d)-2ik integral A conjugate(F)=2k(M1-M2).

Its imaginary part agrees with the differentiated optical theorem:
4 pi Im A(d)=2k Re integral A conjugate(F). The real part is a signed mass relation, not a positive one.

## 2. B3: hidden pockets and nesting

Away from measure-zero original walls,

    Omega1=(D2 minus closure(D1)) disjoint_union H,
    Omega2=(D1 minus closure(D2)) disjoint_union H,

where H is the bounded common fluid outside closure(E). Consequently the hidden term is exactly

    integral_H (|U1|^2-|U2|^2).

Continuation from E cannot remove it. Writing Z=U1-U2 on H gives

    |U1|^2-|U2|^2=|Z|^2+2 Re(Z conjugate(U2)).

The second term has no sign and cannot be discarded.

For nested D1 subset D2, E=G2 and Omega2 is empty, while Omega1=D2 minus closure(D1). Distinct regular-open obstacles give a nonempty directed open defect. Unique continuation makes its mass strictly positive. This recovers the nested sign mechanism with the correct orientation; it does not justify the same sign in the nonnested case.

No regularity of the comparison or hidden-pocket boundaries is needed because all integration was on the old smooth truncated exteriors.

## 3. B3: reflection is conditional covariance, not an exhibited counterpair

For a linear orthogonal reflection T fixing d, the transformed field U_D(Tx) has the same coefficient-one incident plane and the correct complete reflected wall. Direct uniqueness yields U_TD(x)=U_D(Tx) and F_TD(omega)=F_D(T omega), at every frequency.

At a HYPOTHETICAL matched frequency for D and TD, F is reflection-even and A is reflection-odd. Therefore A(d)=0 and integral A conjugate(F)=0. Independently T preserves E and exchanges Omega1 with Omega2, so the complete masses are equal, including any hidden pockets.

This gives an exact conditional 0=0 for the scalar relation, even when the full derivative signal is nonzero. It is not an actual example of a distinct same-data pair and does not prove that a nonsymmetric obstacle can have the required symmetric single-incidence data. The displayed two-ball geometry is admissible and distinct from its reflection, but its far fields are not claimed equal.

Accordingly this is a hostile consistency test of a scalar mechanism, not a refutation by an exhibited counterexample to original uniqueness or to a universal theorem whose antecedent might never occur. A separate global argument could still exclude the entire reflected sector. B3 keeps this distinction explicit.

The separate-defect repair at the end of B3 is correctly labelled an outline in that lane. Complete A3 supplies its missing detailed frequency regularity and rough H01 pairing. Even that completed repair yields A nonzero, not absence of the original coincidence.

## 4. C1: exact meaning of arbitrary entire homogeneous illumination

The conventional precise definition needed for Section 2 is

    h in C-infinity(R3;C),       (Delta+k^2)h=0 on all of R3.

No growth condition or outgoing condition is imposed on h. Only its scattered response is outgoing. This explicit definition was recommended to the lead as a clarity addition; it does not restrict the usual meaning of an entire complex-valued Helmholtz solution.

The response exists for every such h, even if h grows at infinity. On each compact old wall, h has smooth bounded traces of every fixed order. The same invertible fixed-k combined operator used in A3 solves the boundary equation with right side -h. Its layer potential is the unique outgoing scattered field. Adding h gives a homogeneous total field with zero whole Dirichlet trace.

Thus h's possible growth at infinity is irrelevant to direct solvability here. It cancels exactly when the TWO total fields for the same common h are subtracted. This would fail if the two obstacles were given different incident corrections, or if h were only defined outside a source hidden in a comparison defect. Neither is allowed in the claim.

## 5. C1: exact range exclusion

Let T h be the difference of the two scattered responses to common h. Assume A=T h and form

    W_j=partial_k U_j-H_j,       H_j=h+s_j[h].

Then L W_j=-2k U_j and W_j has zero trace on every own old wall. On E the difference W1-W2 is homogeneous. Its frequency part is outgoing by the matched-base sphere argument, and its illumination part is outgoing because common h cancels. The difference has far field A-T h=0.

Rellich gives W1=W2 only on E. The old-wall/other-exposed-wall trace argument then gives zero whole trace for W2 on the FIXED canonical Omega. Its own-wall zero extension and the distance cutoff yield W2 in H01(Omega). The same holds for u=U2|Omega. Hermitian testing gives

    0=B(W2,u)=2k||u||^2,

contradiction. Thus A is outside the EXACT algebraic response range.

No density theorem, Runge approximation, or exact extension from the outer common exterior is assumed. In particular one cannot replace an entire h by a field merely defined on E and assert its extension through the old solids or hidden fluid.

A useful hostile test is the tempting choice h=partial_k p=i(x.d)p. It is not admissible here:

    (Delta+k^2)partial_k p=-2k p.

By contrast, for v perpendicular to d, the angular derivative ik(x.v)p is homogeneous. This is exactly why incidence jets belong to the tested range while the frequency derivative retains the incompatible forcing.

## 6. C1: finite jets, bounded controls, and closure

Every finite derivative in a local smooth incident-direction chart is an entire homogeneous fixed-k solution. Linear direct solvability identifies its response with the corresponding far-field incidence derivative. A finite complex linear combination is again a permitted common h. Hence A is outside every finite span B of those responses.

Such B is closed in L2, so the squared orthogonal residual is strictly positive. Adjoining A raises Gram rank by one. The author's restriction that a determinant requires dependent generators to be removed is correct. No bound uniform in the chosen finite jet family or in geometry follows.

For Herglotz L2 densities, the two-obstacle far-field difference kernel is smooth in both angles, so T_H is compact. The image of each fixed closed L2 ball is norm-compact: from any bounded sequence choose a weakly convergent subsequence; compactness and weak continuity identify a strongly convergent image subsequence with an actual image.

Because A is outside the exact range, its distance to this compact image is positive for each finite nonnegative control bound M. This proves the displayed bounded-control gap. It does NOT give positive distance from the entire unrestricted range. If approximation exists, the control norms must diverge. Neither existence of approximation nor exclusion from closure is proved.

Those distinctions are present in the author text and must remain attached to any summary.

## 7. C1: common similarity and coefficient-one normalization

The transformation

    F_(a R D+t)(theta;d,k)
      =a exp(ik(d-theta).t) F_D(R^-1 theta;R^-1 d,ak)

has the correct observation rotation, incidence rotation, amplitude factor a, and translation phase. The factor exp(ik d.t) in the total field restores coefficient one.

At a matched base, every observation derivative of the complete difference is zero as a function of theta. Prefactor and translation derivatives also multiply that zero. The remaining derivative along a common similarity is

    k a' A-(omega cross d).grad_d delta_F.

If it vanished with a' nonzero, it would put A in the response range of a common first angular incidence derivative, contradicting Section 2. Thus rotations and translations cannot compensate a nonzero scale speed to first order.

This is consistent with the selected affine theorem, since the symmetric part of a similarity velocity is a' I. It does not exclude a zero at the base and does not cover arbitrary non-similarity shape correction.

## 8. C1: actual correction traces and quotient cost

Section 5 is explicitly conditional on a sufficiently smooth ACTUAL shape family at fixed k,d, not on a family inferred from the original matched data. Its needed regularity is that the Eulerian responses exist, solve the homogeneous equation, are outgoing, and are at least C1 up to each complete old wall, with the differentiated physical trace. These are the stated smooth-dependence premises; the section is not a theorem for arbitrary nonsmooth motions.

Let h_j be the real actual outward normal speed and X the chosen common affine reference velocity. With q_j=partial_nu_j U_j and r_j=h_j-X.nu_j,

    V_j=w_j+X.grad U_j=-r_j q_j on the old wall.

The sign is correct. The r_j are real; these traces are not freely chosen complex data.

Under vanishing shape-derivative difference, outgoing comparison gives w1=w2 on E and hence V1=V2 there. This identifies the other exposed boundary pieces of Omega with the ACTUAL correction trace from D1, while own-wall pieces carry the D2 trace. The correction has therefore not been reduced silently to r2 alone.

Unlike the frequency/common-illumination argument, V2 is only asserted to belong to H1(Omega). Its trace need not vanish and it is not placed in H01. The forced identity gives

    B(V2,u)=2 E_S,       E_S=integral grad u.S.grad conjugate(u).

E_S is real because S is real symmetric. Hermitian symmetry also gives B(u,V2)=2 E_S. The map in the second variable is conjugate-linear, which does not affect its quotient norm bound.

Since B(u,h)=0 for h in H01 and ||u||_k=sqrt(2)k||u||_2,

    ||[V2]||_(H1/H01)>=sqrt(2)|E_S|/(k||u||_2).

The stated definite-strain bound follows with the correct factor. This is an exact quotient boundary-class requirement. No max-speed bound, boundary extension constant, compensation existence theorem, or uniform far-field inverse estimate is supplied or silently used.

Dropping the -r_j q_j terms would be the first false line in an attempted unrestricted-compensation exclusion; the author does not drop them.

## 9. Scope verdict and first open arrow

The requested B3 and C1 segments are supported under their explicit physical regularity hypotheses. The C1 illumination definition and the actual outgoing construction above make precise why arbitrary entire growth is permitted. The hidden-mass and reflection scopes are correctly limited, and exact range, bounded-control separation, closure, and real shape traces remain distinct.

These are separate follow-through audit findings. They are not included in the selected A–C service request merely because A3 appears among their dependencies, and no result from a pending or later request is inherited automatically.

Exactly one first open arrow toward the original problem remains:

    a hypothetical original fixed-frequency coincidence forces a common
    homogeneous-illumination or admissible real shape-compensation identity
    that violates these necessary conditions.

No such forcing implication has been established. The original alternatives remain unresolved.

## Reproducibility

Use the exact file hashes above, the bound A3 frequency foundations, and the stated old-wall regularity/outgoing representation. Recompute B3 by subtracting full finite-radius Green identities before the limit. Recompute C1 by the forced Dirichlet pairing on Omega, compactness of the bounded Herglotz response image, and the actual similarity transformation and material wall trace.

Native theorem searches were executed for both nontrivial mechanisms; they returned unrelated identities or different inverse problems. No searched theorem was imported, and failure to find an exact prior statement is not novelty evidence. No numerical result is required for the requested claims, and none is used in this audit.

