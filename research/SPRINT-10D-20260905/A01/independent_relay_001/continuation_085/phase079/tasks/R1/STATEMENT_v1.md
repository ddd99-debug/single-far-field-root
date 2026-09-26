# Actual common-background deformation obstruction

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author R1. This is a complete scoped author statement, not original uniqueness and not a constructed same-data pair. Independent verification has not been called by this author.

Fix the ORIGINAL k>0, d in S^2 and coefficient-one p(x)=exp(ik x dot d). Assume a hypothetical original-admissible distinct same-data pair has the C084 one-active form

    D_j=A_j union C,  j=1,2,
    E=R^3 minus (K_* union closure(C)),

where E is the unbounded common fluid, K_* is its connected compact active filled component, closure(C) is positively separated from K_*, all actual material in K_* is retained in A_j, and C is NONEMPTY. The original obstacles have complete one-sided C-infinity boundaries and connected exteriors G_j. No regularity, finite intersection decomposition or topology assumption is imposed on K_* or its hidden common-fluid pockets. Let U_j be the actual fields for p; they agree on E. No equality in hidden pockets is assumed.

Let P be any nonempty relatively open patch of the smooth boundary of C. Use the normal nu from C into fluid, and put q=partial_nu U_1=partial_nu U_2 on P. The equality holds because the fluid collar of C is in E. Let H=C_c^infinity(P;R). For h in H, let z_j[h] be the ACTUAL outgoing solution on G_j with complete boundary values

    z_j[h]=-h q on P;    z_j[h]=0 on all remaining physical walls.

These are the Eulerian first derivatives obtained by applying the SAME real normal deformation h to C in both obstacles, with A_1,A_2 fixed and the original incidence unchanged. Let

    Lh=z_2[h]^infinity-z_1[h]^infinity

in the real Hilbert space underlying L^2(S^2;C), retaining the entire complex far field.

For each j put Omega_j=int(K_*) intersect G_j. At least one Omega_j is nonempty. For a nonempty Omega_j let

    E_j^R={v in H_0^1(Omega_j;R):
           integral grad v dot grad phi = k^2 integral v phi
           for every phi in H_0^1(Omega_j;R)},
    m_j=dim_R E_j^R.

## A. Actual phase and eigenmode budget

Each m_j is finite and at least two. The real common-wall matching kernel satisfies

    2 dim_R ker L + 2 <= m_j                         (1)

for every nonempty Omega_j. In particular, with

    b=min_(Omega_j nonempty) floor((m_j-2)/2),

one has dim_R ker L<=b. Consequently L has infinite real rank on H.

The two dimensions subtracted in (1) are supplied by U_j and its conjugate, using the ORIGINAL traveling unit plane. Every independent real matching velocity consumes two additional independent complex eigenvectors, its outgoing derivative restriction and its conjugate. Complex linear combinations in this proof do not represent complex obstacles or new physical controls.

## B. Finite actual perturbations break matching outside the kernel

For h in H with Lh nonzero there are genuine original-admissible obstacles

    D_j(t)=A_j union C(t)

for all sufficiently small real t, where boundary(C(t)) is the normal graph s+t h(s)nu(s) on P and is unchanged elsewhere. The two complete actual original-plane far fields satisfy

    F_h(t)=U_(D_2(t))^infinity-U_(D_1(t))^infinity
          =t Lh+R_h(t),       ||R_h(t)||_L2 <= M_h t^2/2.       (2)

Here M_h<infinity is a local bound for the actual second derivative, established by a fixed-domain variational pullback. There is a specified positive admissible radius delta_h in the proof. If 0<|t|<min(delta_h,||Lh||/M_h), with the second restriction omitted when M_h=0, then

    ||F_h(t)||_L2 >= |t| ||Lh||_L2/2 >0.             (3)

All common material C remains physical and all its scattered feedback is recomputed. The active configurations A_1,A_2 stay different and fixed. No deletion of C or freely prescribed effective incident field occurs.

## C. Actual application: finite charts and low multiplicity

Choose any N real-linearly independent h_1,...,h_N in H and apply the common normal graph with displacement sum t_a h_a. This is an admissible C-infinity N-parameter chart for |t| small. Its complete complex far-field difference F(t) is C^2 (indeed real analytic), F(0)=0, and

    rank_R DF(0) >= N-b.                            (4)

More exactly, if r=dim_R(span_R{h_a} intersect ker L), the set of exact matches in this chart is locally contained in a C^1 submanifold of R^N of codimension N-r. This is a containing manifold, not an assertion that the exact matching set is itself a manifold.

If the chosen span meets ker L only in zero, there are sigma>0, M<infinity and delta>0 such that

    ||F(t)||_L2 >= sigma |t|/2 for 0<|t|<delta.      (5)

Such charts exist for every finite N, since the kernel is finite dimensional and H is infinite dimensional. In particular if some nonempty Omega_j has m_j=2 or 3, then b=0: EVERY nonzero real velocity in H breaks matching at first order, and EVERY finite independent normal-graph chart has the isolated matching parameter t=0 locally. The proof applies (1) explicitly to obtain this conclusion; no example with an assumed realized same-data pair is called a construction.

## Scope and first open physical arrow

This excludes robustness of a hypothetical ambiguity under unrestricted common-background wall changes, and bounds the tangent directions of a differentiable family. It does not exclude the original isolated pair at t=0; it does not prove original uniqueness, construct a counterpair, or cover C empty by insertion of a new obstacle. It makes no class-wide eigenmultiplicity or uniform stability assertion. The first open arrow is: rule out an isolated actual same-data configuration in the original class, including C empty, after accounting for the full nonlinear compatibility.
