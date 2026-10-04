# A: independent actual-source range and counterattack record

AUTHOR DERIVATION / CHECKPOINT. These are source-correct preparatory identities and unsuccessful obstruction tests, not a new theorem or terminal bridge. N's complete `TARGETED_PHYSICAL_SCREEN_001.md` and `_002.md` were read after the independent reconstruction; they identify the main formulas as old C099/C104/legacy material. Current P conclusions were not read.

## Fixed object, source, spaces and normalization

Keep the exact polynomial/sheared pair, whole walls Gamma_j, material-to-fluid normals nu_j, and p=exp(iZ). Omega=D2 minus closure(D1) is actual fluid for U1. G2 is the actual common exterior. Nothing here evaluates U2 in D2. Write

    U_j=p+s_j, q1=partial_nu1 U1 on Gamma1,
    T=U1|Gamma2, q=partial_nu2 U1|Gamma2,
    b2=partial_nu2 U2|Gamma2,
    E=trace_Gamma2 P1, Lambda=outgoing exterior DtN for D2,
    G=Dirichlet-to-full-far-field map for D2,
    R=f1-f2=G T, K rho=-E(q1 rho).

Pj denotes the complete actual outgoing Dirichlet solve. Every angular mode and all interactions of the connected surfaces remain. On S64, the TOTAL field obeys (partial_r-Lambda_out)U=(partial_r-Lambda_out)p. Only scattered and differentiated fields are outgoing.

Use the real pairing (z,h)_R=Re integral conjugate(z)h. Let gamma be the positive flux factor for the task's far-field convention. If s=e^(ir)f/r+O(r^-2), gamma=1; if s=e^(ir)f/(4pi r)+O(r^-2), gamma=1/(16pi^2). Keep M=gamma||R||_L2^2 throughout; no incident-amplitude change is made. The same formulas in original units have their corresponding k factor.

All adjoint identities below are initially for smooth data and use the natural Sobolev dualities, or their L2 smoothing extensions. No inverse through q1, q, or b2 is assumed.

## 1. Declared far-field Newton equation, with the moving G retained

On G2 the outgoing difference U1-U2 is P2[T]. Consequently

    q-b2=Lambda T.

For real whole-wall velocities (rho,r), the actual Eulerian responses are

    w1=P1[-q1 rho], w2=P2[-b2 r].

Taking their difference on Gamma2 and then its full far field gives

    DR[rho,r]=G[K rho+b2 r].                         (1)

Outgoing uniqueness makes G injective on these complete boundary data. Thus DR=-R if and only if

    K rho+b2 r=-T.                                  (2)

In contrast, the derivative of the pulled-back moving-target trace is

    DT[rho,r]=K rho+q r.                            (3)

The difference is (Lambda T)r. When differentiating R=G T, the shape derivative of G cancels this term. The two Newton equations coincide at a root; no such base is assumed here. This independent reconstruction agrees with the lead's later message and with N's old-source comparison. It is not claimed as new.

The exact real Hilbert adjoint of the boundary lift L(rho,r)=K rho+b2 r is

    L*_R z=(-Re(conjugate(q1) E* z),
             Re(conjugate(b2) z)).                  (4)

A zero or small adjoint must be tested against the actual -T, not a freely chosen smooth target. A bound against (4) on all tests would still need smooth control regularity and a nonlinear legal-margin argument. No such bound has been obtained for this pair.

## 2. The actual perpendicular forcing is not arbitrary

The imaginary Green identity for U1 on the WHOLE Omega gives

    Im integral_Gamma2 conjugate(T)q=0,             (5)

because the inner trace is zero. The outgoing identity for P2[T] gives

    Im integral conjugate(T)Lambda T=M.             (6)

Subtracting and conjugating the product yields

    integral Im(conjugate(b2)T)=M.                  (7)

Thus the unweighted perpendicular test of the TRACE equation with q vanishes, whereas the corresponding test with the genuine outer-wall b2 in the FAR-FIELD equation is M. Confusing these two statements creates a false obstruction or a false cancellation.

Projecting (2) without division gives the necessary complete real equation

    Im(conjugate(b2) E(q1 rho))
        =Im(conjugate(b2)T).                        (8)

Equation (8) alone is not sufficient if b2 has zeros. The residual E(q1 rho)-T must actually be a smooth real multiple b2 r, including its vanishing and smooth divisibility at every zero. Choosing a phase by dividing through those zeros is prohibited and was not done.

For comparison, C069 req2 selects arbitrary compatible oscillatory targets to prove a finite-loss inverse failure. The actual right-hand side of (8) was neither given a forbidden spectral profile nor shown to meet its counterexample sequence. Smoothness alone makes both the physical right-hand-side coefficients and a separated-wall adjoint small at high frequency; it compares neither their sharp rates nor their ratio. Its estimate cannot be promoted to nonattainment here.

## 3. Actual source annihilator and the remaining outer moment

This section reconstructs the fully read C099 source `6087d9999eeb63da885cc7bc75feabc4d4fc7cc0.txt`, with the b2 coefficient appropriate to (2). The outgoing DtN has adjoint Lambda*, the incoming conjugate problem. It is a mathematical dual, not an additional physical illumination. Green pairing on Omega gives

    E*(q-Lambda* T)=q1.

Indeed for outgoing w=P1[g], its outer Cauchy data are (Eg,Lambda Eg); Green pairing with U1 leaves the inner term conjugate(g)q1. Define

    z_T=i(q-Lambda* T).

Then

    K*_R z_T=0,
    (z_T,T)_R=-M.                                  (9)

For (9), the q term is zero by (5); the remaining term is (6) by the adjoint identity. This provides the old exact inner-only obstruction whenever R is nonzero. R being nonzero has NOT been certified for this polynomial pair, and this is not an obstruction to the authorized joint controls.

For the actual far-field equation (2), put

    beta=Re(conjugate(z_T)b2)
        =-2 Re(conjugate(H T)b2),
    H=(Lambda-Lambda*)/(2i).

The last identity uses q=b2+Lambda T and is pointwise; no zero division occurs. A solution of (2) must satisfy

    integral r beta=M.                             (10)

If beta vanished identically and R were nonzero, (9)-(10) would be a genuine joint source obstruction. Neither premise has been established for this actual pair. If beta is not identically zero, the smooth real choice

    r=M beta / ||beta||_L2^2

satisfies only (10), with minimal L2 cost M/||beta||_L2. Its C^(2,alpha) cost, legality, remaining range equations and nonlinear remainder are not controlled. The complete radiation polarization identity gives H=gamma G*G as a form, so beta is a full-radiation correlation, not a topological loop count.

This is where the annihilator route reaches its concrete researched boundary: an actual value or bound for beta and the remaining generated range is needed. Repeating the scalar moment or the general dual criterion would not advance it.

## 4. A complete-radiation cost check

Let F1 and F2 be the complete far fields of w1 and w2. For every real rho, Green pairing of U1 and w1 on Omega gives

    integral Im(conjugate(b2)K rho)
        =2 gamma Re integral conjugate(R)F1.        (11)

The inner term is -rho|q1|^2 and is real. The two outer outgoing cross-flux terms give the right side by polarization of (6). If (2) holds, the left side is -M by (7), so

    Re integral conjugate(R)F1=-||R||^2/2.

As F1-F2=-R, it follows that

    Re integral conjugate(R)F2=+||R||^2/2,
    ||F1|| >= ||R||/2,  ||F2|| >= ||R||/2.           (12)

These hold if R is nonzero; they are trivial at R=0. They forbid an exact radial linear far-field correction with either wall held fixed at an unmatched pair. They do not forbid joint correction or nonlinear motion. General operator-norm estimates would turn (12) into lower control costs, but the actual constants and nonlinear admissible step have not been bounded here. N identifies this source-radiation mechanism as old preparation.

## 5. Nonlinear and geometric costs retained

Use Y=C^(2,alpha)(Gamma1;R) x C^(2,alpha)(Gamma2;R), with smooth actual graphs. The completely read C069 proof, using the full outgoing form, gives for a fixed sufficiently small neighborhood

    ||R(v)-R(0)-DR(0)v||_L2 <= C_R ||v||_Y^2.

This is fixed-geometry Taylor preparation. It does not give a numerical radius, small residual, a bounded source-specific right inverse, or a successful Newton step. C_R depends on the true exterior inverses and their pulled-back derivatives. An admissible step also needs embedding/reach bounds and preservation of the positive gap. The geometric bound 1/41 alone provides no C_R or inverse bound. No finite tail, finitely many loop amplitudes, or field-norm smallness from a small far field replaces these costs.

## 6. Polynomial geometry does not close a loop reduction

In t=Z-psi coordinates the exact Helmholtz operator is

    partial_X^2+partial_Y^2
    -2 psi_X partial_X partial_t-2 psi_Y partial_Y partial_t
    +(1+|grad psi|^2)partial_t^2-(Delta psi)partial_t+1,
    Delta psi=1/60.

The incident becomes exp(i(t+psi)). The shear is not an isometry or a separation theorem. Two handles neither supply two free complex source amplitudes nor determine the kernel at 1. The exact bound lambda_2<1 in DERIVATION_001 tests the actual whole shell and does not remedy this lack of a complete spectral complement and physical load.

For a small exact ansatz test ONLY, suppose a proposed field in the shell had the special form U=exp(iZ)A(F), A complex C2 on (16,64). At X=Y=0, t=Z, one has |grad F|^2=4t^2(1+1/49) and Delta F=2(1+1/49)-t/30. The equation at t and -t, for the same F=t^2, differs by

    t(-1/15+8i) A'(t^2)=0.

Thus A is constant, and whole zero boundary data would force U=0, contradicting the actual unit plane by continuation in G1. This only rejects that scalar level-function ansatz. It is a coefficient test, not an exclusion of the actual fields; it is not the main output.

No argument continues a field through solid or through a complex singularity. No condition of nonvanishing q_j, zero-free phase, simple spectrum or freely assignable loop winding is imposed.

## First open arrow and status

For this fixed actual pair, establish or refute the bounded smooth real solvability of `-E(q1 rho)+b2 r=-T` in a neighborhood with a quantified nonlinear positive-gap budget. The calculations above neither solve this arrow nor prove it false. In particular they do not establish R=0, R!=0, a controlled near-root, a whole-device exclusion, P1, P2, or D. This is NO_NEW_TERMINAL_BRIDGE and verification is NOT_SUBMITTED.
