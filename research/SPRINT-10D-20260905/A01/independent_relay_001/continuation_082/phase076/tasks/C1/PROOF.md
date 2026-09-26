# C1: exact response-range obstruction and affine compensation cost

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Configured gpt-6-astra/ultra; backend identity UNVERIFIED. Author-side derivation, no independent verification claimed. No current author draft was read. The lead communicated its affine-source formula; the calculation below checks that formula and develops separate consequences. The original full-class problem remains unresolved.

## 1. Exact hypotheses and dependency boundary

Fix the original k>0 and d in S2 and coefficient-one incident p=exp(ik x.d). Suppose, conditionally, that distinct original admissible smooth obstacles D1,D2 have the same complete complex far field. Write Uj for the actual total fields and E for their unbounded common exterior. Interchange indices so that

    Omega = G2 minus closure(E)

is nonempty. This is a bounded open set; hidden common-fluid pockets are retained. No nesting, smoothness of Omega, connected boundary, or deformation path is assumed.

The exact carrying local dependencies actually read are:

1. `phase_075/tasks/B4/PROOF.md`, Sections 1–3, and `CARRYING_FOUNDATIONS.md`: equality on E; the canonical nonempty bounded Omega; zero whole boundary trace; smooth physical-wall regularity; Lipschitz own-wall zero extension; the distance-cutoff proof of H01(Omega).
2. `phase_030/P.md`, Section 2, and the beginning of Section 3: fixed-obstacle analytic frequency dependence, including smooth dependence up to each whole wall, full outgoing spherical DtN, and why the derivative of a *difference that vanishes at the base frequency* is outgoing. The old phase030 conclusion assumed separated nesting; it is not claimed as new and is not silently extended by its verdict.

All additional arguments follow below. No theorem returned by external search is imported: the retrieved statements had other data, media, or boundary assumptions and did not prove the proposed range assertion. Native theorem searches and web retrieval were performed; saved raw available payloads are in SEARCH_RAW.json.

For clarity, the rough cutoff fact used repeatedly is this: if f is smooth in G2 and up to its own smooth wall, has zero trace on that wall and on the whole boundary of Omega, then its own-wall zero extension is Lipschitz on an enclosing ball. Thus |f(x)|<=C dist(x,boundary(Omega)) and |grad f|<=C. The distance cutoff chi_e, zero when dist<=e and one when dist>=2e, obeys |f grad chi_e|<=2C. The measure of the boundary layer tends to zero, without a rate. Therefore chi_e f tends to f in H1 and f belongs to H01(Omega). This proof requires no trace theorem or surface integration on the rough comparison boundary.

## 2. Frequency mismatch cannot be supplied by any common homogeneous illumination

Let F_j(lambda) denote the actual far field for the fixed D_j and exactly exp(i lambda x.d), and set

    A = partial_lambda(F1-F2) at lambda=k.

For any entire complex k-Helmholtz solution h, let H_j=h+s_j[h] be its actual sound-soft total field for D_j, with s_j[h] outgoing, and let T h be the difference of its two scattered far fields. These h are auxiliary tests; the original incidence remains p. The claim is

    A does not belong to {T h : h entire, (Delta+k²)h=0}.       (R)

Suppose A=T h. Set W_j=partial_lambda U_j at k minus H_j. Differentiating the actual PDE and the fixed whole-wall zero condition gives

    (Delta+k²)W_j=-2k U_j in G_j,     W_j=0 on boundary(D_j).

On E, W1-W2 is homogeneous because U1=U2 there. It is outgoing: outside an enclosing sphere the base difference U1-U2 is zero, so differentiating its outgoing relation produces no derivative-DtN term. Equivalently, the leading ik-radius derivative term is proportional to the zero base far-field difference. The auxiliary h cancels between H1 and H2. The far field of W1-W2 is A-T h=0. Rellich and continuation consequently give W1=W2 on E, and only there.

At every boundary point of Omega on its own wall, W2=0. At a boundary point inside G2, the point lies on boundary(D1) and is approached from E. Equality W2=W1 there and the own-wall trace of W1 give W2=0. Hence the cutoff fact makes both U2 and W2 members of H01(Omega).

Put a(f,g)=integral_Omega(grad f.grad conjugate(g)-k² f conjugate(g)), linear in its first argument. The weak equations imply

    a(U2,W2)=0,
    a(W2,U2)=2k integral_Omega |U2|².

The left sides are conjugates, a contradiction since U2 cannot vanish on an open subset of its connected physical exterior. This proves (R). Every old wall was kept; there is no source-free continuation across a solid.

This statement is stronger than A!=0 but still conditional. It supplies neither a contradiction to a coincidence at one frequency nor the frequency derivative as additional given data.

## 3. Incidence jets, the quotient Gram statement, and bounded controls

Choose any local smooth coordinate chart eta on S2 at d. Every finite derivative of exp(ik x.d(eta)) with respect to eta is an entire k-Helmholtz field. Differentiating the linear direct problem with the obstacle fixed identifies its response with the corresponding derivative of F_j. Consequently A is outside the complex span of every finite family

    B_alpha = partial_eta^alpha (F1-F2)(.,d;k).

If B is that finite-dimensional span and P_B is its L2 orthogonal projection, then

    q_B = ||(I-P_B)A||² > 0.                                (G)

Equivalently the Gram rank increases by exactly one upon adjoining A. A determinant is positive only after dependent B_alpha have been removed. No lower bound uniform over obstacles or over increasingly large jet families is asserted.

For Herglotz h_g(x)=integral_S2 exp(ik x.omega)g(omega)domega with g in L2, let T_H g=T h_g. The kernel F1(theta,omega)-F2(theta,omega) is smooth in both angular variables: derivatives of the incident plane have smooth traces on fixed compact walls, the bounded direct solution operator preserves each needed local regularity, and the separated outgoing representation differentiates in observation angle. In particular T_H is compact L2 to L2. By (R), A is outside its range. For every finite M,

    inf_{||g||<=M} ||A-T_H g|| > 0.                          (C)

Indeed a sequence in the ball has a weakly convergent subsequence, and compactness gives convergence of its images to an actual image. A zero infimum would contradict (R). Thus an approximating common-illumination sequence, if one exists, must have unbounded L2 norm. Neither existence of such approximations nor membership of A in the closure of the range follows. No positive distance from the *entire unrestricted range* is claimed.

## 4. Exact common-similarity consequence at the original fixed k

For a>0, rotation R and translation t, direct substitution into Helmholtz, the complete zero boundary condition and radiation gives

    F_{aRD+t}(theta;d,k)
      = a exp(ik(d-theta).t) F_D(R^-1 theta;R^-1 d,ak).       (S)

The amplitude-one incident normalization is preserved: multiply the pulled-back field by exp(ik d.t). The outgoing far-field factor a follows from |R^-1(x-t)/a|=|x|/a-theta.t/a+O(1/|x|). This is a physical transformation law, not a newly chosen incident amplitude.

At the conditional coincidence, all observation-angle derivatives of Delta F vanish because Delta F is the zero whole function of theta. Translation and the derivative of the leading factor a likewise multiply Delta F and disappear. Along a common C1 similarity path through the identity, with rotation generator omega cross and scale speed a', the fixed-k difference derivative is

    k a' A - (omega cross d).grad_d Delta F.                (S1)

If this derivative vanished and a'!=0, it would contradict (R) using a first incidence derivative. Thus rotations and translations cannot compensate a nonzero common scale speed. This does not rule out an isolated coincidence. It also does not apply to arbitrary non-similarity shape corrections.

## 5. Independent affine-source check and a correction-cost consequence

This section concerns an additional, explicitly conditional C1 physical shape family through the same pair, at the original fixed k,d. Let w_j be its Eulerian total-field derivatives, h_j the real outward normal speeds, and assume the far-field difference derivative vanishes. The ordinary differentiated Dirichlet condition is w_j=-h_j q_j on the WHOLE old wall, where q_j=partial_nu_j U_j. Assume smooth dependence sufficient for these derivatives; no such family is inferred from the original data.

For the same real affine vector field X=Mx+b on both obstacles, put S=(M+M^T)/2 and

    V_j=w_j+X.grad U_j.

Direct differentiation, using second derivatives of X equal to zero, gives

    (Delta+k²)V_j = 2 S:Hess U_j.                           (A1)

Since the scattered derivative difference is outgoing homogeneous with zero far field, w1=w2 on E. The base fields and their gradients also agree there, so V1=V2 on E. Write r_j=h_j-X.nu_j. Then on every own wall

    V_j=-r_j q_j.                                          (A2)

These are the actual correction traces. Dropping them would silently restrict the deformation to exactly affine velocity.

The restriction V2 belongs to H1(Omega), without assuming its boundary value zero. Testing (A1) with U2 in H01(Omega), and integrating the Hessian term by the H01 density argument, yields

    a(V2,U2)=2 integral_Omega grad U2.S.grad conjugate(U2).

The right side is real because S is real symmetric, so conjugation also gives

    a(U2,V2)=2 E_S,
    E_S=integral_Omega grad U2.S.grad conjugate(U2).         (A3)

No rough-boundary normal or surface integral is used. Since a(U2,v)=0 for v in H01(Omega), this is a functional on K=H1(Omega)/H01(Omega). Give H1 the norm

    ||v||_k²=integral_Omega(|grad v|²+k²|v|²)

and K its quotient norm. Cauchy-Schwarz and the eigenfunction identity give ||U2||_k=sqrt(2)k||U2||_2, hence

    ||[V2]||_K >= sqrt(2)|E_S|/(k||U2||_2).                (A4)

If S>=sI with s>0, then E_S>=s k²||U2||², and

    ||[V2]||_K >= sqrt(2) s k ||U2||_2 >0.                 (A5)

The analogous estimate holds for S<=-sI by changing its sign. Thus a correction preserving the first-order coincidence must supply a definite nonzero boundary class. This is an exact lower bound in a quotient trace norm, not a lower bound on max|r_j|, not an existence theorem for a correction, and not a proof that all possible corrections are too small. No uniform trace-extension constant for arbitrary touching geometry has been inserted.

## 6. Exact boundary of the two-phase affine restriction

Write u=Re U2 and v=Im U2. The two-phase selfadjoint constraints for an exactly affine velocity are the three real linear conditions

    integral grad u.S.grad u=0,
    integral grad v.S.grad v=0,
    integral grad u.S.grad v=0.

They define a linear map from the six-dimensional real space Sym(3) to R3. Its kernel therefore has dimension at least three. The conditions by themselves cannot eliminate every nonzero strain. If a separate physical argument excludes positive/negative semidefinite S, it follows that the remaining nonzero algebraic kernel strains are indefinite; it does not follow that the kernel is empty.

Testing against the full Dirichlet eigenspace can supply further conditions, and the exterior response can supply further conditions still. The dimension statement is deliberately about the displayed two-phase tests only. It constructs no physical deformation. The auxiliary exact test in HOSTILE_TESTS.md demonstrates that even all interior tests can permit an indefinite fixed-frequency affine branch when the physical incoming/outgoing condition is omitted.

## 7. First unproved original arrow and terminal effect

The first open arrow is: **a fixed-k original same-data coincidence forces an admissible compensating identity or continuation that contradicts the range/correction obstructions above.** No such implication has been proved. Frequency variation is auxiliary; unrestricted physical shape corrections retain the nonzero traces (A2). These conditional restrictions therefore do not prove original alternative A or supply alternative B. They must not be promoted merely because the displayed standalone segments close.

No verifier was called by this support agent. Reproduction: inspect the three local carrying files specified in Section 1, repeat the displayed weak tests and change-of-variables calculation, and run `hostile_test.py` with the installed interpreter. No new runtime or package is required.
